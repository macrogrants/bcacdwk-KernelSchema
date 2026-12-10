# SM100 gemm · 构建器与关联类型（11）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-a1faa2db87c07c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_f32_256x256x512_0_vs32_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a1faa2db87c07c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_f32_o_tnt.cu#L599)

<a id="type-a1faa2db87c07c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_f32_o_tnt.cu#L600)

<a id="type-a1faa2db87c07c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_f32_o_tnt.cu#L646)

<a id="type-a1faa2db87c07c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_f32_o_tnt.cu#L659)

<a id="type-1b3eb5975a29a7"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x128x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1b3eb5975a29a7-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L70)

<a id="type-1b3eb5975a29a7-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L71)

<a id="type-1b3eb5975a29a7-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L121)

<a id="type-1b3eb5975a29a7-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L134)

<a id="type-c3e1b556b03f56"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x128x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c3e1b556b03f56-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L70)

<a id="type-c3e1b556b03f56-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L71)

<a id="type-c3e1b556b03f56-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L121)

<a id="type-c3e1b556b03f56-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L134)

<a id="type-1c8771c95610cf"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x128x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1c8771c95610cf-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L70)

<a id="type-1c8771c95610cf-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L71)

<a id="type-1c8771c95610cf-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L121)

<a id="type-1c8771c95610cf-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L134)

<a id="type-9d8421057d7464"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x128x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9d8421057d7464-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L70)

<a id="type-9d8421057d7464-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L71)

<a id="type-9d8421057d7464-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L121)

<a id="type-9d8421057d7464-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L134)

<a id="type-d23de0ac20be0f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x192x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d23de0ac20be0f-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L151)

<a id="type-d23de0ac20be0f-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L152)

<a id="type-d23de0ac20be0f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L202)

<a id="type-d23de0ac20be0f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L215)

<a id="type-d4a5887dc1aaf1"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x192x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d4a5887dc1aaf1-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L151)

<a id="type-d4a5887dc1aaf1-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L152)

<a id="type-d4a5887dc1aaf1-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L202)

<a id="type-d4a5887dc1aaf1-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L215)

<a id="type-43d53e2ce6eeea"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x192x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-43d53e2ce6eeea-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L151)

<a id="type-43d53e2ce6eeea-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L152)

<a id="type-43d53e2ce6eeea-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L202)

<a id="type-43d53e2ce6eeea-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L215)

<a id="type-ff09d5a6066410"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x192x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ff09d5a6066410-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L151)

<a id="type-ff09d5a6066410-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L152)

<a id="type-ff09d5a6066410-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L202)

<a id="type-ff09d5a6066410-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L215)

<a id="type-ffe309a66ab80f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x256x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ffe309a66ab80f-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L232)

<a id="type-ffe309a66ab80f-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L233)

<a id="type-ffe309a66ab80f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L283)

<a id="type-ffe309a66ab80f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L296)

<a id="type-b4f3313d209879"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x256x256_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b4f3313d209879-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L232)

<a id="type-b4f3313d209879-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L233)

<a id="type-b4f3313d209879-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L283)

<a id="type-b4f3313d209879-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L296)

<a id="type-f38c39dc43c828"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x256x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f38c39dc43c828-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L232)

<a id="type-f38c39dc43c828-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L233)

<a id="type-f38c39dc43c828-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L283)

<a id="type-f38c39dc43c828-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L296)

<a id="type-4eba010b31a4d2"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x256x256_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4eba010b31a4d2-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L232)

<a id="type-4eba010b31a4d2-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L233)

<a id="type-4eba010b31a4d2-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L283)

<a id="type-4eba010b31a4d2-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L296)

<a id="type-6dcaf35aba1434"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x256x512_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6dcaf35aba1434-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L313)

<a id="type-6dcaf35aba1434-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L314)

<a id="type-6dcaf35aba1434-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L364)

<a id="type-6dcaf35aba1434-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L377)

<a id="type-b6ffd2f271194b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x256x512_0_vs32_tnn_align64_o_1sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b6ffd2f271194b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L313)

<a id="type-b6ffd2f271194b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L314)

<a id="type-b6ffd2f271194b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L364)

<a id="type-b6ffd2f271194b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L377)

<a id="type-c8bc244f8dd91b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x256x512_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c8bc244f8dd91b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L313)

<a id="type-c8bc244f8dd91b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L314)

<a id="type-c8bc244f8dd91b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L364)

<a id="type-c8bc244f8dd91b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L377)

<a id="type-840f39f7cf597f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_128x256x512_0_vs32_tnt_align64_o_1sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-840f39f7cf597f-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L313)

<a id="type-840f39f7cf597f-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L314)

<a id="type-840f39f7cf597f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L364)

<a id="type-840f39f7cf597f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L377)

<a id="type-b767ae4c9cc26e"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x128x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b767ae4c9cc26e-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L394)

<a id="type-b767ae4c9cc26e-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L395)

<a id="type-b767ae4c9cc26e-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L445)

<a id="type-b767ae4c9cc26e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L458)

<a id="type-06b58981de6edd"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x128x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-06b58981de6edd-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L394)

<a id="type-06b58981de6edd-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L395)

<a id="type-06b58981de6edd-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L445)

<a id="type-06b58981de6edd-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L458)

<a id="type-0487e8379769e7"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x128x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0487e8379769e7-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L394)

<a id="type-0487e8379769e7-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L395)

<a id="type-0487e8379769e7-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L445)

<a id="type-0487e8379769e7-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L458)

<a id="type-6e83aa6434b8b6"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x128x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6e83aa6434b8b6-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L394)

<a id="type-6e83aa6434b8b6-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L395)

<a id="type-6e83aa6434b8b6-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L445)

<a id="type-6e83aa6434b8b6-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L458)

<a id="type-7aea9211ee8f3f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x192x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7aea9211ee8f3f-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L475)

<a id="type-7aea9211ee8f3f-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L476)

<a id="type-7aea9211ee8f3f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L526)

<a id="type-7aea9211ee8f3f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L539)

<a id="type-b3a10a21c886d0"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x192x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b3a10a21c886d0-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L475)

<a id="type-b3a10a21c886d0-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L476)

<a id="type-b3a10a21c886d0-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L526)

<a id="type-b3a10a21c886d0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L539)

<a id="type-176336f35e9169"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x192x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-176336f35e9169-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L475)

<a id="type-176336f35e9169-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L476)

<a id="type-176336f35e9169-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L526)

<a id="type-176336f35e9169-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L539)

<a id="type-df6bdd474da003"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x192x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-df6bdd474da003-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L475)

<a id="type-df6bdd474da003-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L476)

<a id="type-df6bdd474da003-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L526)

<a id="type-df6bdd474da003-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L539)

<a id="type-5d7a0d6cf22c4d"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x256x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5d7a0d6cf22c4d-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L556)

<a id="type-5d7a0d6cf22c4d-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L557)

<a id="type-5d7a0d6cf22c4d-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L607)

<a id="type-5d7a0d6cf22c4d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L620)

<a id="type-8fbea90e467481"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x256x256_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8fbea90e467481-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L556)

<a id="type-8fbea90e467481-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L557)

<a id="type-8fbea90e467481-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L607)

<a id="type-8fbea90e467481-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L620)

<a id="type-92a7f41fa5f3a3"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x256x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-92a7f41fa5f3a3-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L556)

<a id="type-92a7f41fa5f3a3-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L557)

<a id="type-92a7f41fa5f3a3-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L607)

<a id="type-92a7f41fa5f3a3-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L620)

<a id="type-3cdf0a540c72db"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x256x256_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3cdf0a540c72db-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L556)

<a id="type-3cdf0a540c72db-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L557)

<a id="type-3cdf0a540c72db-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L607)

<a id="type-3cdf0a540c72db-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L620)

<a id="type-249255e4b85dc4"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x256x512_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-249255e4b85dc4-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L637)

<a id="type-249255e4b85dc4-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L638)

<a id="type-249255e4b85dc4-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L688)

<a id="type-249255e4b85dc4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L701)

<a id="type-bcf6b5768ff20a"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x256x512_0_vs32_tnn_align64_o_2sm_epiVs32n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bcf6b5768ff20a-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L637)

<a id="type-bcf6b5768ff20a-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L638)

<a id="type-bcf6b5768ff20a-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L688)

<a id="type-bcf6b5768ff20a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnn_sfd.cu#L701)

<a id="type-27f48090ace552"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x256x512_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-27f48090ace552-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L637)

<a id="type-27f48090ace552-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L638)

<a id="type-27f48090ace552-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L688)

<a id="type-27f48090ace552-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L701)

<a id="type-05592c5f8752ee"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_void_ue4m3xe2m1_256x256x512_0_vs32_tnt_align64_o_2sm_epiVs32t`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-05592c5f8752ee-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L637)

<a id="type-05592c5f8752ee-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L638)

<a id="type-05592c5f8752ee-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L688)

<a id="type-05592c5f8752ee-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_void_nvf4_o_tnt_sfd.cu#L701)

<a id="type-604ec666e83872"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_128x128x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-604ec666e83872-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L66)

<a id="type-604ec666e83872-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L67)

<a id="type-604ec666e83872-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L112)

<a id="type-604ec666e83872-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L125)

<a id="type-7112f2c79290be"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_128x128x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7112f2c79290be-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L66)

<a id="type-7112f2c79290be-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L67)

<a id="type-7112f2c79290be-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L112)

<a id="type-7112f2c79290be-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L125)

<a id="type-e968845948532f"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_128x192x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e968845948532f-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L142)

<a id="type-e968845948532f-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L143)

<a id="type-e968845948532f-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L188)

<a id="type-e968845948532f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L201)

<a id="type-e728c4d04b66e7"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_128x192x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e728c4d04b66e7-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L142)

<a id="type-e728c4d04b66e7-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L143)

<a id="type-e728c4d04b66e7-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L188)

<a id="type-e728c4d04b66e7-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L201)

<a id="type-0eedba7402e4ce"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_128x256x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0eedba7402e4ce-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L218)

<a id="type-0eedba7402e4ce-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L219)

<a id="type-0eedba7402e4ce-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L264)

<a id="type-0eedba7402e4ce-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L277)

<a id="type-e5cf88a32d8439"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_128x256x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e5cf88a32d8439-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L218)

<a id="type-e5cf88a32d8439-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L219)

<a id="type-e5cf88a32d8439-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L264)

<a id="type-e5cf88a32d8439-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L277)

<a id="type-bc371f81fc5596"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_256x128x256_0_vs64_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bc371f81fc5596-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L294)

<a id="type-bc371f81fc5596-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L295)

<a id="type-bc371f81fc5596-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L340)

<a id="type-bc371f81fc5596-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L353)

<a id="type-db084f9656009d"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_256x128x256_0_vs64_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-db084f9656009d-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L294)

<a id="type-db084f9656009d-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L295)

<a id="type-db084f9656009d-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L340)

<a id="type-db084f9656009d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L353)

<a id="type-377fc7e84cabe9"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_256x192x256_0_vs64_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-377fc7e84cabe9-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L370)

<a id="type-377fc7e84cabe9-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L371)

<a id="type-377fc7e84cabe9-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L416)

<a id="type-377fc7e84cabe9-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L429)

<a id="type-2d3f72e9015ae9"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_256x192x256_0_vs64_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2d3f72e9015ae9-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L370)

<a id="type-2d3f72e9015ae9-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L371)

<a id="type-2d3f72e9015ae9-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L416)

<a id="type-2d3f72e9015ae9-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L429)

<a id="type-9de8d619b81981"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_256x256x256_0_vs64_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9de8d619b81981-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L446)

<a id="type-9de8d619b81981-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L447)

<a id="type-9de8d619b81981-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L492)

<a id="type-9de8d619b81981-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L505)

<a id="type-c9e45291e96c66"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_e4m3_256x256x256_0_vs64_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c9e45291e96c66-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L446)

<a id="type-c9e45291e96c66-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L447)

<a id="type-c9e45291e96c66-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L492)

<a id="type-c9e45291e96c66-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_mxf8_q_tnt.cu#L505)

<a id="type-6ec7c5d05b408d"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x128x256_0_vs64_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6ec7c5d05b408d-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L66)

<a id="type-6ec7c5d05b408d-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L67)

<a id="type-6ec7c5d05b408d-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L112)

<a id="type-6ec7c5d05b408d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L125)

<a id="type-6108aa2d8e57b2"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x128x256_0_vs64_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6108aa2d8e57b2-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L66)

<a id="type-6108aa2d8e57b2-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L67)

<a id="type-6108aa2d8e57b2-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L112)

<a id="type-6108aa2d8e57b2-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L125)

<a id="type-0c72ce6c5111a4"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x128x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0c72ce6c5111a4-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L66)

<a id="type-0c72ce6c5111a4-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L67)

<a id="type-0c72ce6c5111a4-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L112)

<a id="type-0c72ce6c5111a4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L125)

<a id="type-694aa85acc0f5b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x128x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-694aa85acc0f5b-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L66)

<a id="type-694aa85acc0f5b-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L67)

<a id="type-694aa85acc0f5b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L112)

<a id="type-694aa85acc0f5b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L125)

<a id="type-6907d19e64e032"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x128x256_0_vs64_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6907d19e64e032-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L66)

<a id="type-6907d19e64e032-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L67)

<a id="type-6907d19e64e032-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L112)

<a id="type-6907d19e64e032-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L125)

<a id="type-2a6165806036ad"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x128x256_0_vs64_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2a6165806036ad-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L66)

<a id="type-2a6165806036ad-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L67)

<a id="type-2a6165806036ad-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L112)

<a id="type-2a6165806036ad-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L125)

<a id="type-0410ba691075bc"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x192x256_0_vs64_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0410ba691075bc-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L142)

<a id="type-0410ba691075bc-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L143)

<a id="type-0410ba691075bc-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L188)

<a id="type-0410ba691075bc-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L201)

<a id="type-a12989698a4d02"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x192x256_0_vs64_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a12989698a4d02-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L142)

<a id="type-a12989698a4d02-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L143)

<a id="type-a12989698a4d02-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L188)

<a id="type-a12989698a4d02-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L201)

<a id="type-5968d63e34c2fe"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x192x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5968d63e34c2fe-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L142)

<a id="type-5968d63e34c2fe-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L143)

<a id="type-5968d63e34c2fe-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L188)

<a id="type-5968d63e34c2fe-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L201)

<a id="type-1011355fa72a52"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x192x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1011355fa72a52-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L142)

<a id="type-1011355fa72a52-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L143)

<a id="type-1011355fa72a52-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L188)

<a id="type-1011355fa72a52-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L201)

<a id="type-24da8dbdc12e98"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x192x256_0_vs64_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-24da8dbdc12e98-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L142)

<a id="type-24da8dbdc12e98-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L143)

<a id="type-24da8dbdc12e98-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L188)

<a id="type-24da8dbdc12e98-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L201)

<a id="type-de800b6212ff00"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x192x256_0_vs64_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-de800b6212ff00-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L142)

<a id="type-de800b6212ff00-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L143)

<a id="type-de800b6212ff00-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L188)

<a id="type-de800b6212ff00-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L201)

<a id="type-7d8308f09fc1fa"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x256_0_vs64_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7d8308f09fc1fa-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L218)

<a id="type-7d8308f09fc1fa-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L219)

<a id="type-7d8308f09fc1fa-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L264)

<a id="type-7d8308f09fc1fa-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L277)

<a id="type-0b0ad818cee228"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x256_0_vs64_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0b0ad818cee228-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L218)

<a id="type-0b0ad818cee228-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L219)

<a id="type-0b0ad818cee228-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L264)

<a id="type-0b0ad818cee228-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L277)

<a id="type-25a40fe54105da"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-25a40fe54105da-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L218)

<a id="type-25a40fe54105da-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L219)

<a id="type-25a40fe54105da-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L264)

<a id="type-25a40fe54105da-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L277)

<a id="type-b7fe1208601ead"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x256_0_vs64_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b7fe1208601ead-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L218)

<a id="type-b7fe1208601ead-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L219)

<a id="type-b7fe1208601ead-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L264)

<a id="type-b7fe1208601ead-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L277)

<a id="type-62b633707efd2c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x256_0_vs64_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-62b633707efd2c-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L218)

<a id="type-62b633707efd2c-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L219)

<a id="type-62b633707efd2c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L264)

<a id="type-62b633707efd2c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L277)

<a id="type-853ef3aa1dace0"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x256_0_vs64_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-853ef3aa1dace0-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L218)

<a id="type-853ef3aa1dace0-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L219)

<a id="type-853ef3aa1dace0-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L264)

<a id="type-853ef3aa1dace0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L277)

<a id="type-6928cd281802c1"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x512_0_vs64_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6928cd281802c1-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L294)

<a id="type-6928cd281802c1-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L295)

<a id="type-6928cd281802c1-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L340)

<a id="type-6928cd281802c1-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L353)

<a id="type-f26ddedf45a015"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x512_0_vs64_tnn_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f26ddedf45a015-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L294)

<a id="type-f26ddedf45a015-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L295)

<a id="type-f26ddedf45a015-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L340)

<a id="type-f26ddedf45a015-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L353)

<a id="type-9d5000804b11be"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x512_0_vs64_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9d5000804b11be-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L294)

<a id="type-9d5000804b11be-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L295)

<a id="type-9d5000804b11be-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L340)

<a id="type-9d5000804b11be-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L353)

<a id="type-0bf1552096c96c"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_128x256x512_0_vs64_tnt_align64_o_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0bf1552096c96c-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L294)

<a id="type-0bf1552096c96c-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L295)

<a id="type-0bf1552096c96c-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L340)

<a id="type-0bf1552096c96c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L353)

<a id="type-30bc9a8b1c876b"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_256x128x256_0_vs64_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-30bc9a8b1c876b-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L370)

<a id="type-30bc9a8b1c876b-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L371)

<a id="type-30bc9a8b1c876b-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L416)

<a id="type-30bc9a8b1c876b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L429)

<a id="type-62e111e5909b48"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_256x128x256_0_vs64_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-62e111e5909b48-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L370)

<a id="type-62e111e5909b48-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L371)

<a id="type-62e111e5909b48-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L416)

<a id="type-62e111e5909b48-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L429)

<a id="type-914291cde514bb"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_256x128x256_0_vs64_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-914291cde514bb-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L294)

<a id="type-914291cde514bb-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L295)

<a id="type-914291cde514bb-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L340)

<a id="type-914291cde514bb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L353)

<a id="type-e2f97df4f6dcab"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_256x128x256_0_vs64_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e2f97df4f6dcab-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L294)

<a id="type-e2f97df4f6dcab-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L295)

<a id="type-e2f97df4f6dcab-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L340)

<a id="type-e2f97df4f6dcab-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_q_tnt.cu#L353)

<a id="type-00e1dda72c589d"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_256x128x256_0_vs64_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-00e1dda72c589d-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L370)

<a id="type-00e1dda72c589d-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L371)

<a id="type-00e1dda72c589d-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L416)

<a id="type-00e1dda72c589d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L429)

<a id="type-6771582042bc52"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_256x128x256_0_vs64_tnt_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6771582042bc52-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L370)

<a id="type-6771582042bc52-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L371)

<a id="type-6771582042bc52-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L416)

<a id="type-6771582042bc52-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnt.cu#L429)

<a id="type-8b7eeff77d8e13"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_256x192x256_0_vs64_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8b7eeff77d8e13-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L446)

<a id="type-8b7eeff77d8e13-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L447)

<a id="type-8b7eeff77d8e13-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L492)

<a id="type-8b7eeff77d8e13-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L505)

<a id="type-6db21494800e1d"></a> **`cutlass3x_sm100_bssptensorop_bsspgemm_ue8m0xe2m1_ue8m0xe2m1_f32_f16_f16_256x192x256_0_vs64_tnn_align64_o_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6db21494800e1d-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L446)

<a id="type-6db21494800e1d-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L447)

<a id="type-6db21494800e1d-7ae2c4"></a> GEMM 选 `ArchTag` / `OpClassTag`。A 为 `ElementPairA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementPairB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L492)

<a id="type-6db21494800e1d-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_mxf4_mxf4_f32_f16_f16_o_tnn.cu#L505)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
