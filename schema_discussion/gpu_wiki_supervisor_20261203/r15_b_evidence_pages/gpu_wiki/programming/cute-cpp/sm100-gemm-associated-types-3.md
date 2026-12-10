# SM100 gemm · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-8062f3342a60cc"></a> **`sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8062f3342a60cc-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L85)

<a id="type-8062f3342a60cc-2f6d57"></a> `SM100_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L109)

<a id="type-8062f3342a60cc-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L201)

<a id="type-189863383c4746"></a> **`sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-189863383c4746-f1c003"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `tuple<ElementA, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L73)

<a id="type-189863383c4746-654cf6"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `tuple<ElementB, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L74)

<a id="type-189863383c4746-c33b3e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L80)

<a id="type-189863383c4746-2f6d57"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group_nosmem / 512x256x256_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L101)

<a id="type-189863383c4746-fb51c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L280)

<a id="type-2e1f6f2ad391e7"></a> **`sm100_sp_gemm_f16_f16_f32_f32_f32_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2e1f6f2ad391e7-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L56)

<a id="type-2e1f6f2ad391e7-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L57)

<a id="type-2e1f6f2ad391e7-5232d0"></a> `SM100_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_1cta_f32_streamk / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L84)

<a id="type-2e1f6f2ad391e7-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L98)

<a id="type-2e1f6f2ad391e7-89ee70"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L99)

<a id="type-17e511ded9b1d9"></a> **`sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-17e511ded9b1d9-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L73)

<a id="type-17e511ded9b1d9-236c6d"></a> `SM100_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L104)

<a id="type-fd2f5c7294c931"></a> **`sm100_conv2d_dgrad_implicit_gemm_f8_f8_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fd2f5c7294c931-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f8_f8_f32_tensorop_f32.cu#L92)

<a id="type-a951a4e6192f2f"></a> **`sm100_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a951a4e6192f2f-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L92)

<a id="type-69602536408414"></a> **`mxf4_mxf6_f32_f16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-69602536408414-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_tn_layout.cu#L96)

<a id="type-69602536408414-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_tn_layout.cu#L99)

<a id="type-69602536408414-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m3n_f32_f16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_tn_layout.cu#L142)

<a id="type-fd62ab161716cb"></a> **`f16_f16_void_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fd62ab161716cb-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L70)

<a id="type-fd62ab161716cb-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L73)

<a id="type-fd62ab161716cb-9f9528"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 64x64x64_4x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L119)

<a id="type-fd62ab161716cb-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L145)

<a id="type-fd62ab161716cb-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L148)

<a id="type-fd62ab161716cb-236c6d"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32t_tensor_op_f32 / 64x128x64_1x4x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L191)

<a id="type-b4362aba33e0ef"></a> **`sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b4362aba33e0ef-f1c003"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `tuple<ElementA, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L73)

<a id="type-b4362aba33e0ef-654cf6"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `tuple<ElementB, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L74)

<a id="type-b4362aba33e0ef-c33b3e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L80)

<a id="type-b4362aba33e0ef-83024c"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_ptr_array / 512x256x256_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L101)

<a id="type-b4362aba33e0ef-fb51c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L230)

<a id="type-8e75bdfee8c4c7"></a> **`f6f4_f8_void_f32_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8e75bdfee8c4c7-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L99)

<a id="type-8e75bdfee8c4c7-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L102)

<a id="type-8e75bdfee8c4c7-9f9528"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L148)

<a id="type-8e75bdfee8c4c7-236c6d"></a> `SM100Only_Device_Gemm_e2m3n_e5m2t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L220)

<a id="type-857d8f26ada026"></a> **`sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-857d8f26ada026-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L84)

<a id="type-857d8f26ada026-83024c"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L108)

<a id="type-857d8f26ada026-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L257)

<a id="type-397adb972f153c"></a> **`sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-397adb972f153c-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-a3a2bcc29c19ae"></a> **`sm100_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a3a2bcc29c19ae-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-12944941efb58d"></a> **`sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-12944941efb58d-f1c003"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `tuple<ElementA, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L73)

<a id="type-12944941efb58d-654cf6"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `tuple<ElementB, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L74)

<a id="type-12944941efb58d-c33b3e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L80)

<a id="type-12944941efb58d-2f6d57"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group_nosmem / 512x256x256_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L101)

<a id="type-12944941efb58d-fb51c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L280)

<a id="type-3defd3ea798288"></a> **`sm100_conv2d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3defd3ea798288-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32_with_fusion.cu#L85)

<a id="type-322994d95e8836"></a> **`sm100_conv1d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-322994d95e8836-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-f42acfed635379"></a> **`sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f42acfed635379-68e831"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L92)

<a id="type-b830d0fc13e66b"></a> **`sm100_gemm_f8_f4_f32_tensor_op_f32_runtime_datatype`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b830d0fc13e66b-08c9e3"></a> `SM100_Device_Gemm_e4m3t_e2m1n_f32t_tensorop_2sm_f32_runtime_datatype / 256x128x128_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f4_f32_tensor_op_f32_runtime_datatype.cu#L93)

<a id="type-2e159b0a1a5ee5"></a> **`mxf4_mxf8_bf16_bf16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2e159b0a1a5ee5-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_nt_layout.cu#L96)

<a id="type-2e159b0a1a5ee5-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_nt_layout.cu#L99)

<a id="type-2e159b0a1a5ee5-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1n_ue8m0xe5m2t_bf16_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_nt_layout.cu#L142)

<a id="type-6bab62d693a98e"></a> **`mxf8_mxf4_f16_bf16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6bab62d693a98e-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_tn_layout.cu#L96)

<a id="type-6bab62d693a98e-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_tn_layout.cu#L99)

<a id="type-6bab62d693a98e-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe4m3t_ue8m0xe2m1n_f16_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_tn_layout.cu#L142)

<a id="type-16a67eb2b4d2ff"></a> **`sm100_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-16a67eb2b4d2ff-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32_with_fusion.cu#L85)

<a id="type-d486e7ffb58c18"></a> **`mxf6_mxf4_f16_f16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d486e7ffb58c18-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_tn_layout.cu#L96)

<a id="type-d486e7ffb58c18-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_tn_layout.cu#L99)

<a id="type-d486e7ffb58c18-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m3t_ue8m0xe2m1n_f16_f16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_tn_layout.cu#L142)

<a id="type-6379b9cf4ba170"></a> **`f8_f6f4_void_f32_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6379b9cf4ba170-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L99)

<a id="type-6379b9cf4ba170-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L102)

<a id="type-6379b9cf4ba170-9f9528"></a> `SM100Only_Device_Gemm_e4m3n_e2m3t_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L148)

<a id="type-6379b9cf4ba170-236c6d"></a> `SM100Only_Device_Gemm_e5m2n_e3m2t_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L220)

<a id="type-449314c0c01354"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_alignx_streamK`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-449314c0c01354-5232d0"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4_StreamK / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx_streamK.cu#L85)

<a id="type-d5aae1aeda9e43"></a> **`sm100_conv2d_dgrad_implicit_gemm_f8_f8_bf16_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d5aae1aeda9e43-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f8_f8_bf16_tensorop_f32.cu#L92)

<a id="type-2440bad0cf0a50"></a> **`mxf4_mxf4_void_f16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2440bad0cf0a50-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_nt_layout.cu#L96)

<a id="type-2440bad0cf0a50-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_nt_layout.cu#L99)

<a id="type-2440bad0cf0a50-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1n_ue8m0xe2m1t_void_f16t_bstensorop_f32 / 128x128x256_1x1x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_nt_layout.cu#L142)

<a id="type-a3a98046a87113"></a> **`sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a3a98046a87113-65b78f"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L88)

<a id="type-a3a98046a87113-83024c"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L99)

<a id="type-a3a98046a87113-16f5f2"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L243)

<a id="type-85c1cf89f2f24b"></a> **`sm100_conv3d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-85c1cf89f2f24b-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32.cu#L92)

<a id="type-bcc7a02ea77aab"></a> **`sm100_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bcc7a02ea77aab-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-010454d49b64a5"></a> **`sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-010454d49b64a5-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L85)

<a id="type-010454d49b64a5-83024c"></a> `SM100_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L109)

<a id="type-010454d49b64a5-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L259)

<a id="type-00e910f5873ce1"></a> **`sm100_conv1d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-00e910f5873ce1-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-b0ca4a273a0244"></a> **`f6f4_f6f4_void_f32_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b0ca4a273a0244-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L100)

<a id="type-b0ca4a273a0244-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L103)

<a id="type-b0ca4a273a0244-236c6d"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L146)

<a id="type-b0ca4a273a0244-9f9528"></a> `SM100Only_Device_Gemm_e2m3t_e2m3n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L220)

<a id="type-334bcd71626925"></a> **`s8_s8_void_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-334bcd71626925-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L70)

<a id="type-334bcd71626925-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L73)

<a id="type-334bcd71626925-9f9528"></a> `SM100Only_Device_Gemm_s8n_s8t_void_s32n_tensor_op_f32 / 64x64x128_4x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L119)

<a id="type-334bcd71626925-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L145)

<a id="type-334bcd71626925-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L148)

<a id="type-334bcd71626925-236c6d"></a> `SM100Only_Device_Gemm_s8t_s8n_void_s32t_tensor_op_f32 / 64x128x128_1x4x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L191)

<a id="type-d6daa3272b8556"></a> **`f6f4_f8_void_f32_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d6daa3272b8556-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L100)

<a id="type-d6daa3272b8556-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L103)

<a id="type-d6daa3272b8556-236c6d"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L146)

<a id="type-d6daa3272b8556-9f9528"></a> `SM100Only_Device_Gemm_e2m3t_e5m2n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L220)

<a id="type-9dd3f5833b7254"></a> **`mxf8_mxf4_f16_bf16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9dd3f5833b7254-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_nt_layout.cu#L96)

<a id="type-9dd3f5833b7254-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_nt_layout.cu#L99)

<a id="type-9dd3f5833b7254-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe4m3n_ue8m0xe2m1t_f16_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_nt_layout.cu#L142)

<a id="type-51b83e63c1d5e2"></a> **`sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_conjugate_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-51b83e63c1d5e2-fbf087"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `tuple<ElementA, TransformA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_conjugate_layout.cu#L65)

<a id="type-51b83e63c1d5e2-ba1988"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `tuple<ElementB, TransformB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_conjugate_layout.cu#L70)

<a id="type-51b83e63c1d5e2-236c6d"></a> `SM100_Device_Gemm_Planar_cf16n_cf16c_f32n_tensorop_1sm / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_conjugate_layout.cu#L100)

<a id="type-51b83e63c1d5e2-5232d0"></a> `SM100_Device_Gemm_Planar_cf16c_cf16c_f32t_tensorop_2sm / 256x64x64_2x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_conjugate_layout.cu#L201)

<a id="type-f599a1e6103d3c"></a> **`mxf4_mxf4_void_f16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f599a1e6103d3c-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_tn_layout.cu#L97)

<a id="type-f599a1e6103d3c-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_tn_layout.cu#L100)

<a id="type-f599a1e6103d3c-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_void_f16t_bstensorop_f32 / 128x128x256_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_tn_layout.cu#L143)

<a id="type-140b6f2eb491a8"></a> **`mxf8_mxf8_void_f8_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-140b6f2eb491a8-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_tn_layout.cu#L96)

<a id="type-140b6f2eb491a8-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_tn_layout.cu#L99)

<a id="type-140b6f2eb491a8-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe5m2t_ue8m0xe5m2n_void_f8t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_tn_layout.cu#L142)

<a id="type-897bfcb591c767"></a> **`sm100_conv3d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-897bfcb591c767-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32.cu#L92)

<a id="type-0aaa855df9d9c9"></a> **`mxf6_mxf6_void_bf16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0aaa855df9d9c9-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_tn_layout.cu#L96)

<a id="type-0aaa855df9d9c9-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_tn_layout.cu#L99)

<a id="type-0aaa855df9d9c9-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m3t_ue8m0xe2m3n_void_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_tn_layout.cu#L142)

<a id="type-91eda6e9f28ff2"></a> **`mxf6_mxf4_f16_f16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-91eda6e9f28ff2-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_nt_layout.cu#L96)

<a id="type-91eda6e9f28ff2-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_nt_layout.cu#L99)

<a id="type-91eda6e9f28ff2-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m3n_ue8m0xe2m1t_f16_f16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_nt_layout.cu#L142)

<a id="type-c16d8ec8f192d9"></a> **`sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c16d8ec8f192d9-f612fa"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `decltype(make_tuple(ElementA{}, ElementSF{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L71)

<a id="type-c16d8ec8f192d9-0e3bb3"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `decltype(make_tuple(ElementB{}, ElementSF{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L72)

<a id="type-c16d8ec8f192d9-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L76)

<a id="type-c16d8ec8f192d9-2f6d57"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L107)

<a id="type-c64090727d7815"></a> **`sm100_gemm_f6_f6_f32_tensor_op_f32_runtime_datatype`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c64090727d7815-08c9e3"></a> `SM100_Device_Gemm_e3m2t_e2m3n_f32t_tensorop_1sm_f32_runtime_datatype / 256x256x128_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f6_f6_f32_tensor_op_f32_runtime_datatype.cu#L93)

<a id="type-996a3d802d32c4"></a> **`sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-996a3d802d32c4-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L84)

<a id="type-996a3d802d32c4-83024c"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L108)

<a id="type-996a3d802d32c4-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L257)

<a id="type-c88934f38132f8"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c88934f38132f8-08c9e3"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_2sm_f32_runtime_datatype / 256x128x128_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype.cu#L93)

<a id="type-80d6447362d995"></a> **`sm100_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-80d6447362d995-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-016b8690f6c81c"></a> **`sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-016b8690f6c81c-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L85)

<a id="type-016b8690f6c81c-83024c"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_2sm_f32_ptr_array / 256x128x64_4x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L109)

<a id="type-016b8690f6c81c-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L259)

<a id="type-458907887f31ae"></a> **`sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-458907887f31ae-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L84)

<a id="type-458907887f31ae-83024c"></a> `SM100_Device_Gemm_f16t_f16n_f32n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L108)

<a id="type-458907887f31ae-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f32_tensor_op_f32_ptr_array.cu#L257)

<a id="type-99c6f5edd91c68"></a> **`sm100_conv3d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-99c6f5edd91c68-68e831"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L93)

<a id="type-05f37d20d93b6f"></a> **`mxf8_mxf6_f16_f8_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-05f37d20d93b6f-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf6_f16_f8_tn_layout.cu#L96)

<a id="type-05f37d20d93b6f-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf6_f16_f8_tn_layout.cu#L99)

<a id="type-05f37d20d93b6f-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe4m3t_ue8m0xe2m3n_f16_f8t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf6_f16_f8_tn_layout.cu#L142)

<a id="type-6c588f32a146fc"></a> **`sm100_conv2d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6c588f32a146fc-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32_with_fusion.cu#L85)

<a id="type-10a193f0aa2e65"></a> **`sm100_conv2d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-10a193f0aa2e65-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32.cu#L92)

<a id="type-85ffbfbe3b9470"></a> **`f8_f8_void_bf16_narrow_mma_n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-85ffbfbe3b9470-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L77)

<a id="type-85ffbfbe3b9470-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L80)

<a id="type-85ffbfbe3b9470-236c6d"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 64x8x128_4x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L117)

<a id="type-3d9221a0f24e48"></a> **`sm100_gemm_f8_f8_f8_tensor_op_s32_batch_alpha_beta`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3d9221a0f24e48-bdd0c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_s32_batch_alpha_beta.cu#L97)

<a id="type-3d9221a0f24e48-236c6d"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1cta_s32_batch_alpha_beta / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_s32_batch_alpha_beta.cu#L108)

<a id="type-9a6f8a4e0a5dd1"></a> **`f8_f8_f16_f8_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9a6f8a4e0a5dd1-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L74)

<a id="type-9a6f8a4e0a5dd1-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L77)

<a id="type-9a6f8a4e0a5dd1-236c6d"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_e4m3t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L132)

<a id="type-9a6f8a4e0a5dd1-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L270)

<a id="type-9a6f8a4e0a5dd1-ec4348"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L271)

<a id="type-9a6f8a4e0a5dd1-d695a0"></a> 全局内存映射 `GmemLayoutAux` 在此特化采用 `GmemLayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L272)

<a id="type-9a6f8a4e0a5dd1-f98fe4"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L363)

<a id="type-533338ba3c75df"></a> **`sm100_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-533338ba3c75df-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-533338ba3c75df-44daa2"></a> 元素或操作数表示 `ElementSrc` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L109)

<a id="type-abf1d67f0ef2c8"></a> **`f8_f8_void_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-abf1d67f0ef2c8-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L70)

<a id="type-abf1d67f0ef2c8-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L73)

<a id="type-abf1d67f0ef2c8-236c6d"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L116)

<a id="type-abf1d67f0ef2c8-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L141)

<a id="type-abf1d67f0ef2c8-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L144)

<a id="type-abf1d67f0ef2c8-9f9528"></a> `SM100Only_Device_Gemm_e4m3t_e5m2n_void_f32t_tensor_op_f32 / 64x128x128_1x4x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L190)

<a id="type-53217b9a03894c"></a> **`sm100_gemm_bf16_bf16_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-53217b9a03894c-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_bf16_bf16_f32_tensor_op_f32.cu#L69)

<a id="type-53217b9a03894c-236c6d"></a> `SM100_Device_Gemm_f16t_f16n_f32t_tensorop_2sm_f32 / 512x512x128_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_bf16_bf16_f32_tensor_op_f32.cu#L100)

<a id="type-41b0180eee9998"></a> **`mxf6_mxf8_void_f32_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-41b0180eee9998-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf8_void_f32_tn_layout.cu#L96)

<a id="type-41b0180eee9998-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf8_void_f32_tn_layout.cu#L99)

<a id="type-41b0180eee9998-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe3m2t_ue8m0xe5m2n_void_f32t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf8_void_f32_tn_layout.cu#L142)

<a id="type-1fc774445f4971"></a> **`sm100_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1fc774445f4971-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-7a3d9b72cea380"></a> **`mxf6_mxf4_f16_f16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7a3d9b72cea380-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_nt_layout.cu#L96)

<a id="type-7a3d9b72cea380-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_nt_layout.cu#L99)

<a id="type-7a3d9b72cea380-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m3n_ue8m0xe2m1t_f16_f16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_nt_layout.cu#L142)

<a id="type-e2a2201c570948"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e2a2201c570948-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L76)

<a id="type-e2a2201c570948-fed41f"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `uint1b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L77)

<a id="type-e2a2201c570948-bdd0c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L95)

<a id="type-e2a2201c570948-236c6d"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_relu_amax_aux / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L106)

<a id="type-e2a2201c570948-f98fe4"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L182)

<a id="type-e2a2201c570948-823ea7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L253)

<a id="type-f44baccd88dd6e"></a> **`sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f44baccd88dd6e-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-72683e3f6bd168"></a> **`mxf4_mxf8_bf16_bf16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-72683e3f6bd168-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_nt_layout.cu#L96)

<a id="type-72683e3f6bd168-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_nt_layout.cu#L99)

<a id="type-72683e3f6bd168-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1n_ue8m0xe5m2t_bf16_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_nt_layout.cu#L142)

<a id="type-bbea5de592d893"></a> **`mxf6_mxf4_f16_f16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bbea5de592d893-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_tn_layout.cu#L96)

<a id="type-bbea5de592d893-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_tn_layout.cu#L99)

<a id="type-bbea5de592d893-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m3t_ue8m0xe2m1n_f16_f16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf4_f16_f16_tn_layout.cu#L142)

<a id="type-216559dc814538"></a> **`mxf4_mxf8_bf16_bf16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-216559dc814538-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_tn_layout.cu#L96)

<a id="type-216559dc814538-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_tn_layout.cu#L99)

<a id="type-216559dc814538-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe5m2n_bf16_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_tn_layout.cu#L142)

<a id="type-69cc2d2dee90c3"></a> **`mxf4_mxf4_void_f16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-69cc2d2dee90c3-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_nt_layout.cu#L96)

<a id="type-69cc2d2dee90c3-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_nt_layout.cu#L99)

<a id="type-69cc2d2dee90c3-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1n_ue8m0xe2m1t_void_f16t_bstensorop_f32 / 128x128x256_1x1x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf4_void_f16_nt_layout.cu#L142)

<a id="type-49417eb312ad88"></a> **`sm100_gemm_f32_f32_f32_simt_align1_bias_relu`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-49417eb312ad88-349184"></a> `TileShape` 的形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L71)

<a id="type-49417eb312ad88-236c6d"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1_bias_relu / 128x128x16`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L116)

<a id="type-49417eb312ad88-6c1114"></a> `TileShape` 的形状在该实例绑定为 128×256×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L141)

<a id="type-49417eb312ad88-2b2d6b"></a> `TileShape` 的形状在该实例绑定为 64×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L211)

<a id="type-49417eb312ad88-639f73"></a> `TileShape` 的形状在该实例绑定为 64×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L281)

<a id="type-d6d9cae4858a4d"></a> **`sm100_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d6d9cae4858a4d-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-39a97161a08eb8"></a> **`sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-39a97161a08eb8-f612fa"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `decltype(make_tuple(ElementA{}, ElementSF{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L71)

<a id="type-39a97161a08eb8-0e3bb3"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `decltype(make_tuple(ElementB{}, ElementSF{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L72)

<a id="type-39a97161a08eb8-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L76)

<a id="type-39a97161a08eb8-2f6d57"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L107)

<a id="type-fabc4a46bbcd04"></a> **`sm100_conv1d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fabc4a46bbcd04-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv1d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-68ed2bc484e627"></a> **`sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-68ed2bc484e627-68e831"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L92)

<a id="type-d639466900f80c"></a> **`sm100_gemm_f32_f32_f32_simt_align1_bias_relu`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d639466900f80c-349184"></a> `TileShape` 的形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L71)

<a id="type-d639466900f80c-236c6d"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1_bias_relu / 128x128x16`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L116)

<a id="type-d639466900f80c-6c1114"></a> `TileShape` 的形状在该实例绑定为 128×256×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L141)

<a id="type-d639466900f80c-2b2d6b"></a> `TileShape` 的形状在该实例绑定为 64×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L211)

<a id="type-d639466900f80c-639f73"></a> `TileShape` 的形状在该实例绑定为 64×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_bias_relu.cu#L281)

<a id="type-2c2cd2b3bd24e5"></a> **`sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_conjugate_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2c2cd2b3bd24e5-fbf087"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `tuple<ElementA, TransformA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_conjugate_layout.cu#L65)

<a id="type-2c2cd2b3bd24e5-ba1988"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `tuple<ElementB, TransformB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_conjugate_layout.cu#L70)

<a id="type-2c2cd2b3bd24e5-236c6d"></a> `SM100_Device_Gemm_Planar_cbf16c_cbf16n_f32n_tensorop_1sm / 128x64x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_conjugate_layout.cu#L100)

<a id="type-1344d23dfc5503"></a> **`sm100_conv3d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1344d23dfc5503-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f8_f8_f16_tensorop_f32.cu#L92)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
