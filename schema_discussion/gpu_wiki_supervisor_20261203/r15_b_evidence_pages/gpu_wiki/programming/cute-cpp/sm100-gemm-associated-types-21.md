# SM100 gemm · 构建器与关联类型（21）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-d534a79583ffb2"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d534a79583ffb2-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L78)

<a id="type-d534a79583ffb2-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L79)

<a id="type-d534a79583ffb2-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L104)

<a id="type-d534a79583ffb2-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L117)

<a id="type-d65fa22f74e9cf"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d65fa22f74e9cf-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L148)

<a id="type-d65fa22f74e9cf-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L149)

<a id="type-d65fa22f74e9cf-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L174)

<a id="type-d65fa22f74e9cf-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L187)

<a id="type-681672c16b4153"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-681672c16b4153-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L148)

<a id="type-681672c16b4153-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L149)

<a id="type-681672c16b4153-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L174)

<a id="type-681672c16b4153-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L187)

<a id="type-f73f99e3d837df"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f73f99e3d837df-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L218)

<a id="type-f73f99e3d837df-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L219)

<a id="type-f73f99e3d837df-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L244)

<a id="type-f73f99e3d837df-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L257)

<a id="type-eee2793aa59f29"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-eee2793aa59f29-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L218)

<a id="type-eee2793aa59f29-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L219)

<a id="type-eee2793aa59f29-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L244)

<a id="type-eee2793aa59f29-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L257)

<a id="type-23438e1d147e3a"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-23438e1d147e3a-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L288)

<a id="type-23438e1d147e3a-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L289)

<a id="type-23438e1d147e3a-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L314)

<a id="type-23438e1d147e3a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L327)

<a id="type-2630025aa681a1"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_e4m3_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2630025aa681a1-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L288)

<a id="type-2630025aa681a1-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L289)

<a id="type-2630025aa681a1-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L314)

<a id="type-2630025aa681a1-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L327)

<a id="type-8d7806a2580fa8"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8d7806a2580fa8-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L78)

<a id="type-8d7806a2580fa8-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L79)

<a id="type-8d7806a2580fa8-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L104)

<a id="type-8d7806a2580fa8-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L117)

<a id="type-28d641874eb6e6"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-28d641874eb6e6-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L78)

<a id="type-28d641874eb6e6-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L79)

<a id="type-28d641874eb6e6-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L104)

<a id="type-28d641874eb6e6-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L117)

<a id="type-56fe7b0f11c82e"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-56fe7b0f11c82e-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L148)

<a id="type-56fe7b0f11c82e-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L149)

<a id="type-56fe7b0f11c82e-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L174)

<a id="type-56fe7b0f11c82e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L187)

<a id="type-0f0a0a74eed464"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0f0a0a74eed464-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L148)

<a id="type-0f0a0a74eed464-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L149)

<a id="type-0f0a0a74eed464-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L174)

<a id="type-0f0a0a74eed464-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L187)

<a id="type-2e2d3a3e21162c"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2e2d3a3e21162c-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L218)

<a id="type-2e2d3a3e21162c-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L219)

<a id="type-2e2d3a3e21162c-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L244)

<a id="type-2e2d3a3e21162c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L257)

<a id="type-0b2920b3866f21"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0b2920b3866f21-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L218)

<a id="type-0b2920b3866f21-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L219)

<a id="type-0b2920b3866f21-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L244)

<a id="type-0b2920b3866f21-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L257)

<a id="type-c8930dfccab9b7"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c8930dfccab9b7-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L288)

<a id="type-c8930dfccab9b7-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L289)

<a id="type-c8930dfccab9b7-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L314)

<a id="type-c8930dfccab9b7-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L327)

<a id="type-4d54e79ec031e5"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4d54e79ec031e5-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L288)

<a id="type-4d54e79ec031e5-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L289)

<a id="type-4d54e79ec031e5-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L314)

<a id="type-4d54e79ec031e5-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L327)

<a id="type-83d9e213bcab11"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-83d9e213bcab11-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L78)

<a id="type-83d9e213bcab11-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L79)

<a id="type-83d9e213bcab11-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L104)

<a id="type-83d9e213bcab11-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L117)

<a id="type-200fda61010ad3"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-200fda61010ad3-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L78)

<a id="type-200fda61010ad3-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L79)

<a id="type-200fda61010ad3-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L104)

<a id="type-200fda61010ad3-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L117)

<a id="type-479e1fa572a87a"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-479e1fa572a87a-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L148)

<a id="type-479e1fa572a87a-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L149)

<a id="type-479e1fa572a87a-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L174)

<a id="type-479e1fa572a87a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L187)

<a id="type-23eab61bdf5f50"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-23eab61bdf5f50-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L148)

<a id="type-23eab61bdf5f50-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L149)

<a id="type-23eab61bdf5f50-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L174)

<a id="type-23eab61bdf5f50-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L187)

<a id="type-c731b2d54a38ba"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c731b2d54a38ba-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L218)

<a id="type-c731b2d54a38ba-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L219)

<a id="type-c731b2d54a38ba-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L244)

<a id="type-c731b2d54a38ba-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L257)

<a id="type-e0342d3d85ac80"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e0342d3d85ac80-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L218)

<a id="type-e0342d3d85ac80-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L219)

<a id="type-e0342d3d85ac80-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L244)

<a id="type-e0342d3d85ac80-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L257)

<a id="type-27d0815fcd8245"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-27d0815fcd8245-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L288)

<a id="type-27d0815fcd8245-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L289)

<a id="type-27d0815fcd8245-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L314)

<a id="type-27d0815fcd8245-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L327)

<a id="type-f5df61305fcfb9"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_f32_f32_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f5df61305fcfb9-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L288)

<a id="type-f5df61305fcfb9-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L289)

<a id="type-f5df61305fcfb9-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L314)

<a id="type-f5df61305fcfb9-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L327)

<a id="type-2fd0ba97bce63e"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_e4m3_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2fd0ba97bce63e-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L403)

<a id="type-2fd0ba97bce63e-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L404)

<a id="type-2fd0ba97bce63e-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L429)

<a id="type-2fd0ba97bce63e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L442)

<a id="type-c71c6b5e96e87e"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_e4m3_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c71c6b5e96e87e-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L403)

<a id="type-c71c6b5e96e87e-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L404)

<a id="type-c71c6b5e96e87e-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L429)

<a id="type-c71c6b5e96e87e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L442)

<a id="type-163a1964b0c4af"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_e4m3_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-163a1964b0c4af-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L473)

<a id="type-163a1964b0c4af-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L474)

<a id="type-163a1964b0c4af-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L499)

<a id="type-163a1964b0c4af-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L512)

<a id="type-e95e65b6666d91"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_e4m3_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e95e65b6666d91-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L473)

<a id="type-e95e65b6666d91-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L474)

<a id="type-e95e65b6666d91-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L499)

<a id="type-e95e65b6666d91-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L512)

<a id="type-95ec76359a46e5"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_e4m3_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-95ec76359a46e5-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L543)

<a id="type-95ec76359a46e5-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L544)

<a id="type-95ec76359a46e5-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L569)

<a id="type-95ec76359a46e5-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L582)

<a id="type-7a3351c3e09406"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_e4m3_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7a3351c3e09406-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L543)

<a id="type-7a3351c3e09406-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L544)

<a id="type-7a3351c3e09406-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L569)

<a id="type-7a3351c3e09406-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L582)

<a id="type-d1ddb09369f177"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_e4m3_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d1ddb09369f177-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L613)

<a id="type-d1ddb09369f177-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L614)

<a id="type-d1ddb09369f177-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L639)

<a id="type-d1ddb09369f177-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L652)

<a id="type-180b0001cb4f02"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_e4m3_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-180b0001cb4f02-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L613)

<a id="type-180b0001cb4f02-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L614)

<a id="type-180b0001cb4f02-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L639)

<a id="type-180b0001cb4f02-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f8_tn.cu#L652)

<a id="type-8e0383b65c4c9c"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8e0383b65c4c9c-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L403)

<a id="type-8e0383b65c4c9c-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L404)

<a id="type-8e0383b65c4c9c-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L429)

<a id="type-8e0383b65c4c9c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L442)

<a id="type-7bb23aa44a5ab6"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7bb23aa44a5ab6-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L403)

<a id="type-7bb23aa44a5ab6-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L404)

<a id="type-7bb23aa44a5ab6-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L429)

<a id="type-7bb23aa44a5ab6-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L442)

<a id="type-36e4dcbd6cb88b"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-36e4dcbd6cb88b-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L473)

<a id="type-36e4dcbd6cb88b-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L474)

<a id="type-36e4dcbd6cb88b-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L499)

<a id="type-36e4dcbd6cb88b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L512)

<a id="type-7679314791b305"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7679314791b305-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L473)

<a id="type-7679314791b305-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L474)

<a id="type-7679314791b305-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L499)

<a id="type-7679314791b305-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L512)

<a id="type-77a152bb87bc78"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-77a152bb87bc78-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L543)

<a id="type-77a152bb87bc78-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L544)

<a id="type-77a152bb87bc78-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L569)

<a id="type-77a152bb87bc78-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L582)

<a id="type-26dd4b77324047"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-26dd4b77324047-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L543)

<a id="type-26dd4b77324047-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L544)

<a id="type-26dd4b77324047-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L569)

<a id="type-26dd4b77324047-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L582)

<a id="type-583ff64538a972"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-583ff64538a972-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L613)

<a id="type-583ff64538a972-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L614)

<a id="type-583ff64538a972-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L639)

<a id="type-583ff64538a972-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L652)

<a id="type-35f000776c722b"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-35f000776c722b-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L613)

<a id="type-35f000776c722b-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L614)

<a id="type-35f000776c722b-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L639)

<a id="type-35f000776c722b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f16_f16_tn.cu#L652)

<a id="type-e7873074fcd851"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f32_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e7873074fcd851-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L403)

<a id="type-e7873074fcd851-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L404)

<a id="type-e7873074fcd851-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L429)

<a id="type-e7873074fcd851-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L442)

<a id="type-6ad305f8b7946f"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f32_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6ad305f8b7946f-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L403)

<a id="type-6ad305f8b7946f-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L404)

<a id="type-6ad305f8b7946f-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L429)

<a id="type-6ad305f8b7946f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L442)

<a id="type-f60425779fda2f"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f32_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f60425779fda2f-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L473)

<a id="type-f60425779fda2f-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L474)

<a id="type-f60425779fda2f-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L499)

<a id="type-f60425779fda2f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L512)

<a id="type-0d1648bc1ab1bf"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f32_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0d1648bc1ab1bf-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L473)

<a id="type-0d1648bc1ab1bf-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L474)

<a id="type-0d1648bc1ab1bf-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L499)

<a id="type-0d1648bc1ab1bf-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L512)

<a id="type-0f5e2e06d6f700"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f32_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0f5e2e06d6f700-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L543)

<a id="type-0f5e2e06d6f700-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L544)

<a id="type-0f5e2e06d6f700-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L569)

<a id="type-0f5e2e06d6f700-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L582)

<a id="type-630418158b9607"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f32_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-630418158b9607-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L543)

<a id="type-630418158b9607-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L544)

<a id="type-630418158b9607-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L569)

<a id="type-630418158b9607-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L582)

<a id="type-16a1e4e62547a3"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f32_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-16a1e4e62547a3-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L613)

<a id="type-16a1e4e62547a3-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L614)

<a id="type-16a1e4e62547a3-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L639)

<a id="type-16a1e4e62547a3-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L652)

<a id="type-54226bbf8378ab"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e3m2_f32_void_f32_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-54226bbf8378ab-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L613)

<a id="type-54226bbf8378ab-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L614)

<a id="type-54226bbf8378ab-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L639)

<a id="type-54226bbf8378ab-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f6_f32_f32_f32_tn.cu#L652)

<a id="type-557415dcf8fea0"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_f16_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-557415dcf8fea0-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L78)

<a id="type-557415dcf8fea0-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L79)

<a id="type-557415dcf8fea0-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L104)

<a id="type-557415dcf8fea0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L117)

<a id="type-c5ce3f6281eee7"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_f16_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c5ce3f6281eee7-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L78)

<a id="type-c5ce3f6281eee7-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L79)

<a id="type-c5ce3f6281eee7-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L104)

<a id="type-c5ce3f6281eee7-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L117)

<a id="type-47f98dd9ea0011"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_f16_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-47f98dd9ea0011-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L148)

<a id="type-47f98dd9ea0011-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L149)

<a id="type-47f98dd9ea0011-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L174)

<a id="type-47f98dd9ea0011-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L187)

<a id="type-043b628959e2bd"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_f16_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-043b628959e2bd-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L148)

<a id="type-043b628959e2bd-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L149)

<a id="type-043b628959e2bd-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L174)

<a id="type-043b628959e2bd-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L187)

<a id="type-30ab20f724331e"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_f16_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-30ab20f724331e-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L218)

<a id="type-30ab20f724331e-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L219)

<a id="type-30ab20f724331e-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L244)

<a id="type-30ab20f724331e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L257)

<a id="type-ef037cbb5fb0cc"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_f16_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ef037cbb5fb0cc-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L218)

<a id="type-ef037cbb5fb0cc-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L219)

<a id="type-ef037cbb5fb0cc-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L244)

<a id="type-ef037cbb5fb0cc-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L257)

<a id="type-eb20844c371e32"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-eb20844c371e32-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L288)

<a id="type-eb20844c371e32-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L289)

<a id="type-eb20844c371e32-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L314)

<a id="type-eb20844c371e32-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L327)

<a id="type-4ea7ddfc919db3"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4ea7ddfc919db3-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L288)

<a id="type-4ea7ddfc919db3-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L289)

<a id="type-4ea7ddfc919db3-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L314)

<a id="type-4ea7ddfc919db3-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L327)

<a id="type-bccb2019d10912"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bccb2019d10912-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L403)

<a id="type-bccb2019d10912-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L404)

<a id="type-bccb2019d10912-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L429)

<a id="type-bccb2019d10912-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L442)

<a id="type-d55c26f609ea5b"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d55c26f609ea5b-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L403)

<a id="type-d55c26f609ea5b-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L404)

<a id="type-d55c26f609ea5b-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L429)

<a id="type-d55c26f609ea5b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L442)

<a id="type-381438fa7ed6b0"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-381438fa7ed6b0-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L473)

<a id="type-381438fa7ed6b0-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L474)

<a id="type-381438fa7ed6b0-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L499)

<a id="type-381438fa7ed6b0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L512)

<a id="type-d66d03feb4c76a"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d66d03feb4c76a-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L473)

<a id="type-d66d03feb4c76a-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L474)

<a id="type-d66d03feb4c76a-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L499)

<a id="type-d66d03feb4c76a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L512)

<a id="type-4a01ed8ef180e4"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4a01ed8ef180e4-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L543)

<a id="type-4a01ed8ef180e4-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L544)

<a id="type-4a01ed8ef180e4-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L569)

<a id="type-4a01ed8ef180e4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L582)

<a id="type-b6094c0f3d36c0"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b6094c0f3d36c0-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L543)

<a id="type-b6094c0f3d36c0-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L544)

<a id="type-b6094c0f3d36c0-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L569)

<a id="type-b6094c0f3d36c0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L582)

<a id="type-1ffeff6ed4ddc4"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1ffeff6ed4ddc4-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L613)

<a id="type-1ffeff6ed4ddc4-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L614)

<a id="type-1ffeff6ed4ddc4-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L639)

<a id="type-1ffeff6ed4ddc4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L652)

<a id="type-b1b64a932f0ca0"></a> **`cutlass3x_sm100_sptensorop_spgemm_e3m2_e4m3_f32_void_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b1b64a932f0ca0-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L613)

<a id="type-b1b64a932f0ca0-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L614)

<a id="type-b1b64a932f0ca0-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L639)

<a id="type-b1b64a932f0ca0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f6_f8_f32_f16_f16_tn.cu#L652)

<a id="type-e6a877c7d55cf0"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_f16_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e6a877c7d55cf0-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L78)

<a id="type-e6a877c7d55cf0-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L79)

<a id="type-e6a877c7d55cf0-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L104)

<a id="type-e6a877c7d55cf0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L117)

<a id="type-cd39655002fb15"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_f16_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-cd39655002fb15-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L78)

<a id="type-cd39655002fb15-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L79)

<a id="type-cd39655002fb15-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L104)

<a id="type-cd39655002fb15-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L117)

<a id="type-8c341758705410"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_f16_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8c341758705410-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L148)

<a id="type-8c341758705410-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L149)

<a id="type-8c341758705410-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L174)

<a id="type-8c341758705410-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L187)

<a id="type-c7cfa75cbe125a"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_f16_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c7cfa75cbe125a-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L148)

<a id="type-c7cfa75cbe125a-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L149)

<a id="type-c7cfa75cbe125a-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L174)

<a id="type-c7cfa75cbe125a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L187)

<a id="type-671961d5f047e7"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_f16_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-671961d5f047e7-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L218)

<a id="type-671961d5f047e7-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L219)

<a id="type-671961d5f047e7-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L244)

<a id="type-671961d5f047e7-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L257)

<a id="type-208747b5b6b720"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_f16_f16_256x128x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-208747b5b6b720-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L218)

<a id="type-208747b5b6b720-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L219)

<a id="type-208747b5b6b720-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L244)

<a id="type-208747b5b6b720-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L257)

<a id="type-43a3d749183fa3"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-43a3d749183fa3-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L288)

<a id="type-43a3d749183fa3-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L289)

<a id="type-43a3d749183fa3-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L314)

<a id="type-43a3d749183fa3-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L327)

<a id="type-e274fbc8a99b06"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_f16_f16_256x256x256_0_tnt_align32_q_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e274fbc8a99b06-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L288)

<a id="type-e274fbc8a99b06-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L289)

<a id="type-e274fbc8a99b06-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L314)

<a id="type-e274fbc8a99b06-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L327)

<a id="type-38b4b32cb4a852"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-38b4b32cb4a852-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L403)

<a id="type-38b4b32cb4a852-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L404)

<a id="type-38b4b32cb4a852-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L429)

<a id="type-38b4b32cb4a852-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L442)

<a id="type-be3fd80c5d2209"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_void_f16_128x128x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-be3fd80c5d2209-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L403)

<a id="type-be3fd80c5d2209-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L404)

<a id="type-be3fd80c5d2209-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L429)

<a id="type-be3fd80c5d2209-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L442)

<a id="type-c851cb77ad7041"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c851cb77ad7041-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L473)

<a id="type-c851cb77ad7041-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L474)

<a id="type-c851cb77ad7041-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L499)

<a id="type-c851cb77ad7041-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L512)

<a id="type-491f185c16e09e"></a> **`cutlass3x_sm100_sptensorop_spgemm_e4m3_e2m1_f32_void_f16_128x256x256_0_tnt_align32_q_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-491f185c16e09e-6b9b6d"></a> 回写路径 `OpClassEpilogue` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L473)

<a id="type-491f185c16e09e-cae83e"></a> 运算类 `OpClassMainLoop` 在此特化采用 `arch::OpClassSparseTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L474)

<a id="type-491f185c16e09e-cc1f6c"></a> GEMM 选 `ArchTag` / `OpClassMainLoop`。A 为 `ElementA`，采用 `LayoutA`、元素对齐 `kAlignmentA`；B 为 `ElementB`，采用 `LayoutB`、对齐 `kAlignmentB`。累加器 `ElementAccumulator`；tile `MmaTileShape`、cluster `ClusterShape`、级数策略 `StageCount`、调度 `KernelScheduleType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L499)

<a id="type-491f185c16e09e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/narrow_precision/sm100_sp_gemm_f8_f4_f32_f16_f16_tn.cu#L512)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
