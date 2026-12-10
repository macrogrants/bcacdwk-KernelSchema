# HOPPER gemm · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## 51_hopper_gett · `::main`

<a id="gate-bdffd86a0361b3b8"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(BatModeStridesA{})` 必须等于 `rank(BatModeStridesC{})`。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L196)

<a id="gate-5d6fe372e368c8af"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(BatModeStridesB{})` 必须等于 `rank(BatModeStridesC{})`。 [cutlass@f3fde583 第 197 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L197)

<a id="gate-1e90394b9b2c5c69"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(ColModeStridesB{})` 必须等于 `rank(RowModeStridesC{})`。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L194)

<a id="gate-2ea97f150aac60fd"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(RedModeStridesA{})` 必须等于 `rank(RedModeStridesB{})`。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L195)

<a id="gate-aefeec7ea9acd9f3"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`rank(RowModeStridesA{})` 必须等于 `rank(RowModeStridesC{})`。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L193)

## 51_hopper_gett · `::make_stride_tuple`

<a id="gate-0826161e01e103ab"></a> `Rank` 必须大于 `1`。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L117)

## 52_hopper_gather_scatter_fusion · `ExampleRunner`

<a id="gate-16631fe72397219f"></a> 以下任选一项：（同时满足：（`GatherModeM` 必须为真）；（`GatherModeN` 必须为假）；（`GatherModeK` 必须为假））；（同时满足：（`GatherModeM` 必须为假）；（`GatherModeN` 必须为真）；（`GatherModeK` 必须为假））；（同时满足：（`GatherModeM` 必须为假）；（`GatherModeN` 必须为假）；（`GatherModeK` 必须为真））。 [cutlass@f3fde583 第 245 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L245)

<a id="gate-f4c34649b143f884"></a> 以下任选一项：（同时满足：（`GatherModeM` 必须为真）；（`GatherModeN` 必须为假）；（`GatherModeK` 必须为假））；（同时满足：（`GatherModeM` 必须为假）；（`GatherModeN` 必须为真）；（`GatherModeK` 必须为假））；（同时满足：（`GatherModeM` 必须为假）；（`GatherModeN` 必须为假）；（`GatherModeK` 必须为真））。 [cutlass@df18f5e4 第 245 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L245)

## 53_hopper_gemm_permute · `::select_tile_shape`

<a id="gate-3f8dd0af5c320b10"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`TileSize` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L255)

<a id="gate-e539bfbf6996edbd"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`TileSize` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L255)

<a id="gate-c41a299ee6f2a996"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`TileSize` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 255 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L255)

## 67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling · `if defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`

<a id="gate-8764fee1b673cddb"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L190)

<a id="gate-3f085ed535d44e38"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@f3fde583 第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L190)

<a id="gate-26fae9c557ea06d6"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@df18f5e4 第 184 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L184)

## 67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling · `GroupScaleConfig`

<a id="gate-1b7ece69eb0fc8d7"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`size<0>(TileShape{})` 必须等于 `ScaleGranularityM * ScaleMsPerTile`。 [cutlass@df18f5e4 第 143 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L143)

<a id="gate-4c4daee34203b45a"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`size<1>(TileShape{})` 必须等于 `ScaleGranularityN * ScaleNsPerTile`。 [cutlass@df18f5e4 第 145 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L145)

## 67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling · `GroupScaleGemm`

<a id="gate-507b3760756cb034"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@df18f5e4 第 236 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L236)

## 67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling · `if defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`

<a id="gate-9638b0c6bb08e2c7"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L182)

<a id="gate-85ae1a2678f2fc92"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@f3fde583 第 199 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L199)

<a id="gate-461fef57fccd2bdf"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@71275920 第 182 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L182)

## 68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling · `GroupScaleConfig`

<a id="gate-8ee498e32639835b"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)` 生效时，`size<0>(TileShape{})` 必须等于 `ScaleGranularityM * ScaleMsPerTile`。 [cutlass@df18f5e4 第 151 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L151)

<a id="gate-538182eec3bff960"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)` 生效时，`size<1>(TileShape{})` 必须等于 `ScaleGranularityN * ScaleNsPerTile`。 [cutlass@df18f5e4 第 153 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L153)

## 68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling · `GroupScaleGemm`

<a id="gate-46cfc8ae09076fa4"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@df18f5e4 第 225 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L225)

## 68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling · `tag`

<a id="gate-b94999aa7086ca49"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L194)

<a id="gate-428bab8a47a156fb"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L194)

## 68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups · `tag`

<a id="gate-7b8ca3da6f9b0caa"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L196)

<a id="gate-b17dfec8979f1511"></a> 当 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)` 生效时，`ElementAccumulator`、`ElementBlockScale` 必须满足“类型相同”。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L196)

## activation_kernel · `::array_convert`

<a id="gate-182cb1a2721fd254"></a> `T::kElements` 必须等于 `U::kElements`。 [cutlass@e8ecfad7 第 45 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/activation_kernel.cuh#L45)

## gated_stride · `gated_stride`

<a id="gate-0e00d50251e2706d"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 67 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L67)

<a id="gate-929a9c0fee6e807b"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L79)

<a id="gate-3d1e811ce427a80a"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L91)

<a id="gate-02570c0ca95a3e55"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L103)

<a id="gate-a4ba699fdaeb20fd"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L115)

<a id="gate-3c32fdf94acb57fd"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L127)

<a id="gate-39578ddfc9088489"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L139)

<a id="gate-fe6ca15f1bd2d88e"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/gated_stride.hpp#L151)

## gather_gemm · `GemmGather`

<a id="gate-306f7fd8d4040e62"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L83)

<a id="gate-a10cc38895cc102a"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L83)

<a id="gate-989443a646beab94"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 83 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L83)

<a id="gate-331869cc8f24fc3d"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L132)

<a id="gate-8efc1a8c04d88095"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@f3fde583 第 132 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L132)

<a id="gate-af846a756eeee2f2"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@71275920 第 132 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L132)

<a id="gate-e3297f484f35a078"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L94)

<a id="gate-55aaf59433a2c924"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L94)

<a id="gate-23464eedfd138bce"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@71275920 第 94 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L94)

<a id="gate-2dd953c650ed02da"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 66 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L66)

<a id="gate-8a5faa7a90efa75c"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 66 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L66)

<a id="gate-bebf9f2bb2fc8ca5"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 66 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L66)

<a id="gate-4b6948663bf67e9d"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L127)

<a id="gate-5be884a35b5cb3fb"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L127)

<a id="gate-9526ed4f54a494da"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@71275920 第 127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L127)

## gather_gemm · `GemmGather::operator()`

<a id="gate-4cbc96be024db623"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 296 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L296)

<a id="gate-7e3caad8c3608966"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 296 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L296)

<a id="gate-daf778b6b327a8cb"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@71275920 第 296 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L296)

<a id="gate-b678603a85f61774"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 297 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L297)

<a id="gate-c1f8e9f77ce0f2e2"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 297 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L297)

<a id="gate-f7c4ddef38f28d9e"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@71275920 第 297 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L297)

<a id="gate-3281023ab9af79c2"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L298)

<a id="gate-f357c4a471b3561f"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 298 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L298)

<a id="gate-e80a25ab9be9724c"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 298 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L298)

<a id="gate-b5ba7f272c4b396d"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 299 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L299)

<a id="gate-1eb2ab27a7da5fcc"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 299 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L299)

<a id="gate-bcb1f2d829bafb81"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 299 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L299)

## gemm_with_blockwise_scaling · `::Gemm3x`

<a id="gate-c797cdecdb10f498"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `rank(typename EpilogueParams::LayoutD{})`。 [cutlass@df18f5e4 第 492 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L492)

<a id="gate-8a516368554bbf54"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 494 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L494)

<a id="gate-dba04749b9b4ca90"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename EpilogueParams::LayoutC{})`。 [cutlass@df18f5e4 第 493 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L493)

<a id="gate-6ad27416f0821c46"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename MainloopParams::LayoutB{})`。 [cutlass@df18f5e4 第 491 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L491)

## gemm_with_blockwise_scaling · `::gett_epilogue`

<a id="gate-3dc24ec564f0f5df"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 290 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L290)

<a id="gate-08750632f6331a40"></a> `rank(typename EpilogueParams::LayoutD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 291 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L291)

## gemm_with_blockwise_scaling · `::gett_mainloop`

<a id="gate-02bdfc51b012a033"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 192 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L192)

<a id="gate-31fb12efe3666621"></a> `rank(typename MainloopParams::LayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 193 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L193)

## gemm_with_groupwise_scaling · `::Gemm3x`

<a id="gate-23cb4b09738c5c69"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `rank(typename EpilogueParams::LayoutD{})`。 [cutlass@df18f5e4 第 506 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L506)

<a id="gate-134a451225b1ab24"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `rank(typename EpilogueParams::LayoutD{})`。 [cutlass@df18f5e4 第 508 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L508)

<a id="gate-a20da7f37ed793ec"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 508 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L508)

<a id="gate-30f65473b821f9f9"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 510 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L510)

<a id="gate-1cc831f388c20d38"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename EpilogueParams::LayoutC{})`。 [cutlass@df18f5e4 第 507 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L507)

<a id="gate-9190013ab6ef98db"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename EpilogueParams::LayoutC{})`。 [cutlass@df18f5e4 第 509 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L509)

<a id="gate-167d96356f5e151b"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename MainloopParams::LayoutB{})`。 [cutlass@df18f5e4 第 505 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L505)

<a id="gate-6fd13c700457234b"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `rank(typename MainloopParams::LayoutB{})`。 [cutlass@df18f5e4 第 507 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L507)

## gemm_with_groupwise_scaling · `::gett_epilogue`

<a id="gate-b3df7930018dea39"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 304 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L304)

<a id="gate-26975092fa503655"></a> `rank(typename EpilogueParams::LayoutC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 299 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L299)

<a id="gate-b141f41768c233af"></a> `rank(typename EpilogueParams::LayoutD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 305 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L305)

<a id="gate-c2ed9249fcff8a99"></a> `rank(typename EpilogueParams::LayoutD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 300 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L300)

## gemm_with_groupwise_scaling · `::gett_mainloop`

<a id="gate-4b24802e9ba59263"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 192 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L192)

<a id="gate-38a426aa78631cf2"></a> `rank(typename MainloopParams::LayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 192 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L192)

<a id="gate-be50812b6edcf129"></a> `rank(typename MainloopParams::LayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 193 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L193)

<a id="gate-64b522402799c4a0"></a> `rank(typename MainloopParams::LayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 193 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L193)

## permute_traits · `::make_original_layout`

<a id="gate-0caca3bbe331209f"></a> `rank(Shape{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L138)

<a id="gate-15ad52531a265985"></a> `rank(Shape{})` 必须等于 `3`。 [cutlass@f3fde583 第 138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L138)

## permute_traits · `::make_permute_layout`

<a id="gate-5013ebcdc4d79f1f"></a> `rank(Shape{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L81)

<a id="gate-4207ef624e622334"></a> `rank(Shape{})` 必须等于 `3`。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L81)

## permute_traits · `::reshape`

<a id="gate-3bbcff8a90eaf735"></a> 当 `条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`I` 必须小于 `tuple_size_v<TargetShape>`。 [cutlass@e8ecfad7 第 68 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L68)

<a id="gate-49777bd0f8f67d62"></a> 当 `条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`I` 必须小于 `tuple_size_v<TargetShape>`。 [cutlass@f3fde583 第 68 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/permute_traits.hpp#L68)

## tile_scheduler_group · `PersistentTileSchedulerSm90GroupTileShapeDependent`

<a id="gate-e4cff02391861268"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 43 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/tile_scheduler_group.hpp#L43)

## tma_load_testbed · `::tma_test_device_cute`

<a id="gate-c9fbdaa939b295f7"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load_testbed.hpp#L62)

<a id="gate-25aa7e56078c0e8f"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@df18f5e4 第 62 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/tma_load_testbed.hpp#L62)

<a id="gate-7d2e02545f16d15a"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`tAsA 的 mode 1 长度` 必须等于 `1`。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_load_testbed.hpp#L112)

<a id="gate-7762e887a3de3acf"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`tAsA 的 mode 1 长度` 必须等于 `1`。 [cutlass@df18f5e4 第 112 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/hopper/tma_load_testbed.hpp#L112)

## tma_mcast_load_testbed · `::tma_test_device_cute`

<a id="gate-df8d02e6be1dcae3"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_mcast_load_testbed.hpp#L64)

## tma_store_testbed · `::tma_test_device_cute`

<a id="gate-4f721c5c99293ff3"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`product_each(shape(cta_tiler))` 必须等于 `product_each(shape(smem_layout))`。 [cutlass@f3fde583 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store_testbed.hpp#L61)

<a id="gate-d1f87e4d2ec77137"></a> 当 `编译分支 CUDA_12_0_SM90_FEATURES_SUPPORTED` 生效时，`tBsB 的 mode 1 长度` 必须等于 `1`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/hopper/tma_store_testbed.hpp#L110)

[返回HOPPER gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-12878772f)
