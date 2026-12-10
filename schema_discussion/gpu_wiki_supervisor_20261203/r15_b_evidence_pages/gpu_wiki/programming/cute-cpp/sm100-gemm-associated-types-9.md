# SM100 gemm · 构建器与关联类型（9）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e841e85fb20f68"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x256x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e841e85fb20f68-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L218)

<a id="type-e841e85fb20f68-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L219)

<a id="type-e841e85fb20f68-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L264)

<a id="type-e841e85fb20f68-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L277)

<a id="type-9407679ce2d717"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x256x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9407679ce2d717-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L218)

<a id="type-9407679ce2d717-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L219)

<a id="type-9407679ce2d717-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L264)

<a id="type-9407679ce2d717-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L277)

<a id="type-f40f464ee3ff7b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x256x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f40f464ee3ff7b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L218)

<a id="type-f40f464ee3ff7b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L219)

<a id="type-f40f464ee3ff7b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L264)

<a id="type-f40f464ee3ff7b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L277)

<a id="type-89dd2cbe987fe2"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x256x512_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-89dd2cbe987fe2-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L294)

<a id="type-89dd2cbe987fe2-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L295)

<a id="type-89dd2cbe987fe2-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L340)

<a id="type-89dd2cbe987fe2-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L353)

<a id="type-32f8519f561a80"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x256x512_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-32f8519f561a80-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L294)

<a id="type-32f8519f561a80-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L295)

<a id="type-32f8519f561a80-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L340)

<a id="type-32f8519f561a80-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L353)

<a id="type-b380183b25ebf6"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x256x512_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b380183b25ebf6-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L294)

<a id="type-b380183b25ebf6-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L295)

<a id="type-b380183b25ebf6-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L340)

<a id="type-b380183b25ebf6-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L353)

<a id="type-cfd28c0f299928"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_128x256x512_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-cfd28c0f299928-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L294)

<a id="type-cfd28c0f299928-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L295)

<a id="type-cfd28c0f299928-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L340)

<a id="type-cfd28c0f299928-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L353)

<a id="type-8d095fe8a384ff"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x128x256_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8d095fe8a384ff-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L370)

<a id="type-8d095fe8a384ff-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L371)

<a id="type-8d095fe8a384ff-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L416)

<a id="type-8d095fe8a384ff-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L429)

<a id="type-c3eebacd9709ff"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x128x256_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c3eebacd9709ff-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L370)

<a id="type-c3eebacd9709ff-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L371)

<a id="type-c3eebacd9709ff-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L416)

<a id="type-c3eebacd9709ff-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L429)

<a id="type-4df5047563549d"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x128x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4df5047563549d-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L370)

<a id="type-4df5047563549d-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L371)

<a id="type-4df5047563549d-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L416)

<a id="type-4df5047563549d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L429)

<a id="type-ea94cd109ea725"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x128x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ea94cd109ea725-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L370)

<a id="type-ea94cd109ea725-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L371)

<a id="type-ea94cd109ea725-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L416)

<a id="type-ea94cd109ea725-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L429)

<a id="type-ad915106198d75"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x192x256_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ad915106198d75-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L446)

<a id="type-ad915106198d75-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L447)

<a id="type-ad915106198d75-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L492)

<a id="type-ad915106198d75-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L505)

<a id="type-ef8e75017c1382"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x192x256_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ef8e75017c1382-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L446)

<a id="type-ef8e75017c1382-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L447)

<a id="type-ef8e75017c1382-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L492)

<a id="type-ef8e75017c1382-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L505)

<a id="type-c305cb88faa317"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x192x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c305cb88faa317-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L446)

<a id="type-c305cb88faa317-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L447)

<a id="type-c305cb88faa317-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L492)

<a id="type-c305cb88faa317-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L505)

<a id="type-382cc6fdf6aea6"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x192x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-382cc6fdf6aea6-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L446)

<a id="type-382cc6fdf6aea6-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L447)

<a id="type-382cc6fdf6aea6-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L492)

<a id="type-382cc6fdf6aea6-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L505)

<a id="type-a6cdd1a7347992"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x256x256_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a6cdd1a7347992-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L522)

<a id="type-a6cdd1a7347992-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L523)

<a id="type-a6cdd1a7347992-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L568)

<a id="type-a6cdd1a7347992-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L581)

<a id="type-098b0009c4aa5b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x256x256_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-098b0009c4aa5b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L522)

<a id="type-098b0009c4aa5b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L523)

<a id="type-098b0009c4aa5b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L568)

<a id="type-098b0009c4aa5b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L581)

<a id="type-50f4685a09782a"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x256x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-50f4685a09782a-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L522)

<a id="type-50f4685a09782a-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L523)

<a id="type-50f4685a09782a-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L568)

<a id="type-50f4685a09782a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L581)

<a id="type-166cdcef27abcb"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x256x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-166cdcef27abcb-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L522)

<a id="type-166cdcef27abcb-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L523)

<a id="type-166cdcef27abcb-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L568)

<a id="type-166cdcef27abcb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L581)

<a id="type-8b91a89cae619c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x256x512_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8b91a89cae619c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L598)

<a id="type-8b91a89cae619c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L599)

<a id="type-8b91a89cae619c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L644)

<a id="type-8b91a89cae619c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L657)

<a id="type-bbb4fa160eddfd"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x256x512_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bbb4fa160eddfd-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L598)

<a id="type-bbb4fa160eddfd-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L599)

<a id="type-bbb4fa160eddfd-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L644)

<a id="type-bbb4fa160eddfd-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnn.cu#L657)

<a id="type-238f27497c7357"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x256x512_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-238f27497c7357-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L598)

<a id="type-238f27497c7357-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L599)

<a id="type-238f27497c7357-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L644)

<a id="type-238f27497c7357-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L657)

<a id="type-957613754f666c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_f16_256x256x512_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-957613754f666c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L598)

<a id="type-957613754f666c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L599)

<a id="type-957613754f666c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L644)

<a id="type-957613754f666c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_f16_o_tnt.cu#L657)

<a id="type-28650265ee300b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x128x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-28650265ee300b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L70)

<a id="type-28650265ee300b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L71)

<a id="type-28650265ee300b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L121)

<a id="type-28650265ee300b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L134)

<a id="type-a8caf8ee51514c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x128x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a8caf8ee51514c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L70)

<a id="type-a8caf8ee51514c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L71)

<a id="type-a8caf8ee51514c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L121)

<a id="type-a8caf8ee51514c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L134)

<a id="type-bdf8b3cccd63fc"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x128x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bdf8b3cccd63fc-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L70)

<a id="type-bdf8b3cccd63fc-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L71)

<a id="type-bdf8b3cccd63fc-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L121)

<a id="type-bdf8b3cccd63fc-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L134)

<a id="type-0c2ceda1c93992"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x128x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0c2ceda1c93992-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L70)

<a id="type-0c2ceda1c93992-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L71)

<a id="type-0c2ceda1c93992-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L121)

<a id="type-0c2ceda1c93992-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L134)

<a id="type-296076149d27c2"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x192x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-296076149d27c2-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L151)

<a id="type-296076149d27c2-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L152)

<a id="type-296076149d27c2-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L202)

<a id="type-296076149d27c2-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L215)

<a id="type-318fa3a27b9e3c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x192x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-318fa3a27b9e3c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L151)

<a id="type-318fa3a27b9e3c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L152)

<a id="type-318fa3a27b9e3c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L202)

<a id="type-318fa3a27b9e3c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L215)

<a id="type-d84f6e96260a7f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x192x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d84f6e96260a7f-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L151)

<a id="type-d84f6e96260a7f-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L152)

<a id="type-d84f6e96260a7f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L202)

<a id="type-d84f6e96260a7f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L215)

<a id="type-6894d381ee2ac0"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x192x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6894d381ee2ac0-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L151)

<a id="type-6894d381ee2ac0-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L152)

<a id="type-6894d381ee2ac0-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L202)

<a id="type-6894d381ee2ac0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L215)

<a id="type-b3be88aa177f49"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x256x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b3be88aa177f49-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L232)

<a id="type-b3be88aa177f49-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L233)

<a id="type-b3be88aa177f49-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L283)

<a id="type-b3be88aa177f49-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L296)

<a id="type-9533dd16a6aad9"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x256x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9533dd16a6aad9-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L232)

<a id="type-9533dd16a6aad9-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L233)

<a id="type-9533dd16a6aad9-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L283)

<a id="type-9533dd16a6aad9-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L296)

<a id="type-b816e56eabde9d"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x256x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b816e56eabde9d-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L232)

<a id="type-b816e56eabde9d-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L233)

<a id="type-b816e56eabde9d-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L283)

<a id="type-b816e56eabde9d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L296)

<a id="type-6323a42e3a12cb"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x256x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6323a42e3a12cb-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L232)

<a id="type-6323a42e3a12cb-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L233)

<a id="type-6323a42e3a12cb-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L283)

<a id="type-6323a42e3a12cb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L296)

<a id="type-81de5eeb56e095"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x256x512_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-81de5eeb56e095-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L313)

<a id="type-81de5eeb56e095-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L314)

<a id="type-81de5eeb56e095-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L364)

<a id="type-81de5eeb56e095-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L377)

<a id="type-b9f478a5e25d91"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x256x512_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b9f478a5e25d91-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L313)

<a id="type-b9f478a5e25d91-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L314)

<a id="type-b9f478a5e25d91-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L364)

<a id="type-b9f478a5e25d91-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L377)

<a id="type-6b5890c0780dd8"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x256x512_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6b5890c0780dd8-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L313)

<a id="type-6b5890c0780dd8-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L314)

<a id="type-6b5890c0780dd8-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L364)

<a id="type-6b5890c0780dd8-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L377)

<a id="type-6bcaa072536541"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_128x256x512_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6bcaa072536541-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L313)

<a id="type-6bcaa072536541-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L314)

<a id="type-6bcaa072536541-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L364)

<a id="type-6bcaa072536541-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L377)

<a id="type-b37761afcebc25"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x128x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b37761afcebc25-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L394)

<a id="type-b37761afcebc25-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L395)

<a id="type-b37761afcebc25-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L445)

<a id="type-b37761afcebc25-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L458)

<a id="type-04ff4e373469a2"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x128x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-04ff4e373469a2-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L394)

<a id="type-04ff4e373469a2-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L395)

<a id="type-04ff4e373469a2-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L445)

<a id="type-04ff4e373469a2-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L458)

<a id="type-61527c56422254"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x128x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-61527c56422254-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L394)

<a id="type-61527c56422254-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L395)

<a id="type-61527c56422254-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L445)

<a id="type-61527c56422254-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L458)

<a id="type-6cca9eb82db756"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x128x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6cca9eb82db756-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L394)

<a id="type-6cca9eb82db756-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L395)

<a id="type-6cca9eb82db756-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L445)

<a id="type-6cca9eb82db756-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L458)

<a id="type-8ea659cd95d049"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x192x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8ea659cd95d049-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L475)

<a id="type-8ea659cd95d049-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L476)

<a id="type-8ea659cd95d049-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L526)

<a id="type-8ea659cd95d049-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L539)

<a id="type-131a71ef41d983"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x192x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-131a71ef41d983-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L475)

<a id="type-131a71ef41d983-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L476)

<a id="type-131a71ef41d983-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L526)

<a id="type-131a71ef41d983-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L539)

<a id="type-3dce919d37e844"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x192x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3dce919d37e844-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L475)

<a id="type-3dce919d37e844-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L476)

<a id="type-3dce919d37e844-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L526)

<a id="type-3dce919d37e844-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L539)

<a id="type-43c3d31637feaa"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x192x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-43c3d31637feaa-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L475)

<a id="type-43c3d31637feaa-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L476)

<a id="type-43c3d31637feaa-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L526)

<a id="type-43c3d31637feaa-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L539)

<a id="type-7058a85e1462ad"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x256x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7058a85e1462ad-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L556)

<a id="type-7058a85e1462ad-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L557)

<a id="type-7058a85e1462ad-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L607)

<a id="type-7058a85e1462ad-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L620)

<a id="type-4ba1ffcb5e87c4"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x256x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4ba1ffcb5e87c4-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L556)

<a id="type-4ba1ffcb5e87c4-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L557)

<a id="type-4ba1ffcb5e87c4-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L607)

<a id="type-4ba1ffcb5e87c4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L620)

<a id="type-c810b98e0f1fac"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x256x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c810b98e0f1fac-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L556)

<a id="type-c810b98e0f1fac-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L557)

<a id="type-c810b98e0f1fac-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L607)

<a id="type-c810b98e0f1fac-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L620)

<a id="type-1b668a7bdf2315"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x256x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1b668a7bdf2315-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L556)

<a id="type-1b668a7bdf2315-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L557)

<a id="type-1b668a7bdf2315-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L607)

<a id="type-1b668a7bdf2315-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L620)

<a id="type-48c94f22ab7a49"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x256x512_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-48c94f22ab7a49-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L637)

<a id="type-48c94f22ab7a49-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L638)

<a id="type-48c94f22ab7a49-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L688)

<a id="type-48c94f22ab7a49-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L701)

<a id="type-5bccf1558703eb"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x256x512_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5bccf1558703eb-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L637)

<a id="type-5bccf1558703eb-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L638)

<a id="type-5bccf1558703eb-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L688)

<a id="type-5bccf1558703eb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnn_sfd.cu#L701)

<a id="type-26e4ec0a36b724"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x256x512_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-26e4ec0a36b724-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L637)

<a id="type-26e4ec0a36b724-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L638)

<a id="type-26e4ec0a36b724-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L688)

<a id="type-26e4ec0a36b724-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L701)

<a id="type-0ca9a39227d8e4"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_ue4m3xe2m1_256x256x512_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0ca9a39227d8e4-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L637)

<a id="type-0ca9a39227d8e4-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L638)

<a id="type-0ca9a39227d8e4-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L688)

<a id="type-0ca9a39227d8e4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_sfd.cu#L701)

<a id="type-d1a388762ba5e8"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x128x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d1a388762ba5e8-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L66)

<a id="type-d1a388762ba5e8-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L67)

<a id="type-d1a388762ba5e8-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L112)

<a id="type-d1a388762ba5e8-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L125)

<a id="type-008bb9e182b160"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x128x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-008bb9e182b160-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L66)

<a id="type-008bb9e182b160-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L67)

<a id="type-008bb9e182b160-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L112)

<a id="type-008bb9e182b160-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L125)

<a id="type-eed1c2493c319e"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x128x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-eed1c2493c319e-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L66)

<a id="type-eed1c2493c319e-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L67)

<a id="type-eed1c2493c319e-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L112)

<a id="type-eed1c2493c319e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L125)

<a id="type-a084b96e90d876"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x128x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a084b96e90d876-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L66)

<a id="type-a084b96e90d876-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L67)

<a id="type-a084b96e90d876-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L112)

<a id="type-a084b96e90d876-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L125)

<a id="type-ad16f20fa51ab8"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x192x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ad16f20fa51ab8-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L142)

<a id="type-ad16f20fa51ab8-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L143)

<a id="type-ad16f20fa51ab8-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L188)

<a id="type-ad16f20fa51ab8-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L201)

<a id="type-d65f7164af7657"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x192x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d65f7164af7657-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L142)

<a id="type-d65f7164af7657-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L143)

<a id="type-d65f7164af7657-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L188)

<a id="type-d65f7164af7657-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L201)

<a id="type-35ace96682da14"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x192x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-35ace96682da14-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L142)

<a id="type-35ace96682da14-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L143)

<a id="type-35ace96682da14-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L188)

<a id="type-35ace96682da14-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L201)

<a id="type-e082c5790da4db"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x192x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e082c5790da4db-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L142)

<a id="type-e082c5790da4db-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L143)

<a id="type-e082c5790da4db-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L188)

<a id="type-e082c5790da4db-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L201)

<a id="type-704c1225f1b556"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x256x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-704c1225f1b556-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L218)

<a id="type-704c1225f1b556-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L219)

<a id="type-704c1225f1b556-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L264)

<a id="type-704c1225f1b556-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L277)

<a id="type-ca3494302c77fe"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x256x256_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ca3494302c77fe-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L218)

<a id="type-ca3494302c77fe-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L219)

<a id="type-ca3494302c77fe-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L264)

<a id="type-ca3494302c77fe-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L277)

<a id="type-d66b1b0c93f3ed"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x256x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d66b1b0c93f3ed-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L218)

<a id="type-d66b1b0c93f3ed-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L219)

<a id="type-d66b1b0c93f3ed-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L264)

<a id="type-d66b1b0c93f3ed-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L277)

<a id="type-41a6db2b7733b4"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x256x256_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-41a6db2b7733b4-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L218)

<a id="type-41a6db2b7733b4-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L219)

<a id="type-41a6db2b7733b4-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L264)

<a id="type-41a6db2b7733b4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L277)

<a id="type-fd322c78acecd0"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x256x512_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fd322c78acecd0-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L294)

<a id="type-fd322c78acecd0-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L295)

<a id="type-fd322c78acecd0-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L340)

<a id="type-fd322c78acecd0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L353)

<a id="type-62a0817e32d459"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x256x512_0_vs32_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-62a0817e32d459-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L294)

<a id="type-62a0817e32d459-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L295)

<a id="type-62a0817e32d459-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L340)

<a id="type-62a0817e32d459-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L353)

<a id="type-e168d19f18615b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x256x512_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e168d19f18615b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L294)

<a id="type-e168d19f18615b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L295)

<a id="type-e168d19f18615b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L340)

<a id="type-e168d19f18615b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L353)

<a id="type-fb76d850bdc5fb"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_128x256x512_0_vs32_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fb76d850bdc5fb-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L294)

<a id="type-fb76d850bdc5fb-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L295)

<a id="type-fb76d850bdc5fb-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L340)

<a id="type-fb76d850bdc5fb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L353)

<a id="type-99c44bbcf6f5a0"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_256x128x256_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-99c44bbcf6f5a0-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L370)

<a id="type-99c44bbcf6f5a0-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L371)

<a id="type-99c44bbcf6f5a0-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L416)

<a id="type-99c44bbcf6f5a0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L429)

<a id="type-df32cb841fa76b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_256x128x256_0_vs32_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-df32cb841fa76b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L370)

<a id="type-df32cb841fa76b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L371)

<a id="type-df32cb841fa76b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L416)

<a id="type-df32cb841fa76b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnn.cu#L429)

<a id="type-707aa73ea7bc5c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_256x128x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-707aa73ea7bc5c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L370)

<a id="type-707aa73ea7bc5c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L371)

<a id="type-707aa73ea7bc5c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L416)

<a id="type-707aa73ea7bc5c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L429)

<a id="type-bb1b3a3ba3223e"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f32_f32_256x128x256_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bb1b3a3ba3223e-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L370)

<a id="type-bb1b3a3ba3223e-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L371)

<a id="type-bb1b3a3ba3223e-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L416)

<a id="type-bb1b3a3ba3223e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f32_f32_o_tnt.cu#L429)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
