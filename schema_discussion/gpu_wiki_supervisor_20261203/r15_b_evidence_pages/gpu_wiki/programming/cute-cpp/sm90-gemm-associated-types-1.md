# SM90 gemm · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-13c99c5ab5f288"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-13c99c5ab5f288-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L81)

<a id="type-13c99c5ab5f288-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L83)

<a id="type-13c99c5ab5f288-6d4444"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L84)

<a id="type-13c99c5ab5f288-2f6d57"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_group_gemm_pingpong / 128x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L108)

<a id="type-3dc5fc5bbc2fb1"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-3dc5fc5bbc2fb1-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L81)

<a id="type-3dc5fc5bbc2fb1-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L83)

<a id="type-3dc5fc5bbc2fb1-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L84)

<a id="type-3dc5fc5bbc2fb1-2f6d57"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_group_gemm / 128x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L108)

<a id="type-0d2144daee1fd5"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-0d2144daee1fd5-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L81)

<a id="type-0d2144daee1fd5-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L83)

<a id="type-0d2144daee1fd5-6d4444"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L84)

<a id="type-0d2144daee1fd5-83024c"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L108)

<a id="type-d54fea8ac567f1"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-d54fea8ac567f1-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L81)

<a id="type-d54fea8ac567f1-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L83)

<a id="type-d54fea8ac567f1-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L84)

<a id="type-d54fea8ac567f1-83024c"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array / 128x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L108)

<a id="type-e58bdf5e4fbaf6"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-e58bdf5e4fbaf6-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L81)

<a id="type-e58bdf5e4fbaf6-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L83)

<a id="type-e58bdf5e4fbaf6-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L84)

<a id="type-e58bdf5e4fbaf6-2f6d57"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_group_gemm / 128x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L108)

<a id="type-95e9027359baa9"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-95e9027359baa9-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L81)

<a id="type-95e9027359baa9-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L83)

<a id="type-95e9027359baa9-6d4444"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L84)

<a id="type-95e9027359baa9-83024c"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L108)

<a id="type-901d5a8f442f78"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-901d5a8f442f78-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L81)

<a id="type-901d5a8f442f78-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L83)

<a id="type-901d5a8f442f78-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L84)

<a id="type-901d5a8f442f78-83024c"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array / 128x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L108)

<a id="type-9202469bb3cfd2"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-9202469bb3cfd2-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L81)

<a id="type-9202469bb3cfd2-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L83)

<a id="type-9202469bb3cfd2-6d4444"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L84)

<a id="type-9202469bb3cfd2-2f6d57"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_group_gemm_pingpong / 128x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_group_gemm_pingpong.cu#L108)

<a id="type-728bfe56d62169"></a> **`gemm_complex_sm90`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_F64_MMA_ENABLED)`。

<a id="type-728bfe56d62169-3622d7"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaComplexTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm90.cu#L65)

<a id="type-5bb1825765c4fd"></a> **`gemm_complex_sm90`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_F64_MMA_ENABLED)`。

<a id="type-5bb1825765c4fd-3622d7"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaComplexTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm90.cu#L65)

<a id="type-97d02644f0beb5"></a> **`sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-97d02644f0beb5-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_pingpong / 128x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L86)

<a id="type-f71f5284614c03"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-f71f5284614c03-bf6507"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L90)

<a id="type-44cd957ae13155"></a> **`sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-44cd957ae13155-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-44cd957ae13155-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-44cd957ae13155-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-44cd957ae13155-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L112)

<a id="type-44cd957ae13155-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L159)

<a id="type-44cd957ae13155-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L206)

<a id="type-44cd957ae13155-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L256)

<a id="type-aa8eb5cdee958a"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_reduce`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-aa8eb5cdee958a-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_reduce.cu#L68)

<a id="type-aa8eb5cdee958a-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_RowReduce`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_reduce.cu#L96)

<a id="type-1fcd19dc1f1639"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-1fcd19dc1f1639-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L67)

<a id="type-1fcd19dc1f1639-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L71)

<a id="type-1fcd19dc1f1639-b9ea57"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L73)

<a id="type-1fcd19dc1f1639-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_AuxLoadF16_RowMajor`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L105)

<a id="type-1fcd19dc1f1639-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L236)

<a id="type-288315617e0697"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-288315617e0697-bf6507"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L90)

<a id="type-6d1a7f4edaf936"></a> **`sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-6d1a7f4edaf936-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L63)

<a id="type-6d1a7f4edaf936-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-6d1a7f4edaf936-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L88)

<a id="type-6d1a7f4edaf936-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L109)

<a id="type-6d1a7f4edaf936-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L154)

<a id="type-6d1a7f4edaf936-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L199)

<a id="type-6d1a7f4edaf936-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L247)

<a id="type-cfcc4d4b854bdd"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-cfcc4d4b854bdd-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast.cu#L68)

<a id="type-cfcc4d4b854bdd-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast.cu#L72)

<a id="type-cfcc4d4b854bdd-dbafcc"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast.cu#L74)

<a id="type-cfcc4d4b854bdd-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_RowBroadcastF16`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast.cu#L101)

<a id="type-60cbaea87c33e4"></a> **`sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-60cbaea87c33e4-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L63)

<a id="type-60cbaea87c33e4-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-60cbaea87c33e4-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L88)

<a id="type-60cbaea87c33e4-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L109)

<a id="type-60cbaea87c33e4-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L154)

<a id="type-60cbaea87c33e4-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L199)

<a id="type-60cbaea87c33e4-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L247)

<a id="type-57ee6215e2bfe8"></a> **`sm90_gemm_s8_s8_s8_tensor_op_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-57ee6215e2bfe8-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L85)

<a id="type-c356bbb65acca1"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c356bbb65acca1-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L66)

<a id="type-c356bbb65acca1-236c6d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L89)

<a id="type-c356bbb65acca1-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L106)

<a id="type-97f5c3fc94cfcb"></a> **`sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-97f5c3fc94cfcb-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L64)

<a id="type-97f5c3fc94cfcb-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L65)

<a id="type-97f5c3fc94cfcb-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L89)

<a id="type-97f5c3fc94cfcb-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L111)

<a id="type-97f5c3fc94cfcb-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L157)

<a id="type-97f5c3fc94cfcb-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L203)

<a id="type-97f5c3fc94cfcb-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L252)

<a id="type-4d32f9bf254a61"></a> **`sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-4d32f9bf254a61-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L85)

<a id="type-4666240ae9c9bd"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-4666240ae9c9bd-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load.cu#L68)

<a id="type-4666240ae9c9bd-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load.cu#L72)

<a id="type-4666240ae9c9bd-b9ea57"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load.cu#L74)

<a id="type-4666240ae9c9bd-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_AuxLoadF16_RowMajor`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load.cu#L106)

<a id="type-56ed9d44ddabea"></a> **`sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-56ed9d44ddabea-fc67ff"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L63)

<a id="type-56ed9d44ddabea-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L64)

<a id="type-56ed9d44ddabea-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L88)

<a id="type-56ed9d44ddabea-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L109)

<a id="type-56ed9d44ddabea-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L154)

<a id="type-56ed9d44ddabea-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L199)

<a id="type-56ed9d44ddabea-a29d03"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L247)

<a id="type-187d61706cb4cc"></a> **`sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-187d61706cb4cc-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32 / 128x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L86)

<a id="type-ba3ea898d98a60"></a> **`sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-ba3ea898d98a60-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-ba3ea898d98a60-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-ba3ea898d98a60-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L89)

<a id="type-ba3ea898d98a60-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L112)

<a id="type-ba3ea898d98a60-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L159)

<a id="type-ba3ea898d98a60-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L206)

<a id="type-ba3ea898d98a60-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L256)

<a id="type-9cb68cf0a32bc6"></a> **`sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-9cb68cf0a32bc6-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L66)

<a id="type-9cb68cf0a32bc6-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L67)

<a id="type-9cb68cf0a32bc6-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L91)

<a id="type-9cb68cf0a32bc6-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L112)

<a id="type-9cb68cf0a32bc6-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L157)

<a id="type-9cb68cf0a32bc6-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L202)

<a id="type-9cb68cf0a32bc6-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L251)

<a id="type-bc3ec096931967"></a> **`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-bc3ec096931967-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L88)

<a id="type-ed31807d35575f"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-ed31807d35575f-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L67)

<a id="type-ed31807d35575f-5232d0"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L90)

<a id="type-ed31807d35575f-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L109)

<a id="type-70aed77b97d6b8"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_bias_elementwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-70aed77b97d6b8-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_bias_elementwise.cu#L65)

<a id="type-70aed77b97d6b8-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_ReLU`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_bias_elementwise.cu#L93)

<a id="type-40988d5e0b164a"></a> **`sm90_gemm_f32_f32_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-40988d5e0b164a-236c6d"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32 / 64x128x32_1x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L86)

<a id="type-83a563b09d76b5"></a> **`sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-83a563b09d76b5-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized / 128x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L86)

<a id="type-bf480e71ebd298"></a> **`sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-bf480e71ebd298-bf6507"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L96)

<a id="type-a2bf7cd2bc3294"></a> **`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a2bf7cd2bc3294-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L88)

<a id="type-016d36b159e6a2"></a> **`sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-016d36b159e6a2-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-016d36b159e6a2-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-016d36b159e6a2-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L89)

<a id="type-016d36b159e6a2-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L111)

<a id="type-016d36b159e6a2-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L157)

<a id="type-016d36b159e6a2-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L204)

<a id="type-016d36b159e6a2-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L253)

<a id="type-844a6f9296ac64"></a> **`sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-844a6f9296ac64-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L64)

<a id="type-844a6f9296ac64-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L65)

<a id="type-844a6f9296ac64-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L89)

<a id="type-844a6f9296ac64-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L111)

<a id="type-844a6f9296ac64-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L157)

<a id="type-844a6f9296ac64-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L203)

<a id="type-844a6f9296ac64-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L252)

<a id="type-654aa33f603af4"></a> **`sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-654aa33f603af4-208129"></a> `TileShape_MNK` 的形状在该实例绑定为 128×192×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L66)

<a id="type-654aa33f603af4-a39e13"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_2,_1,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L85)

<a id="type-654aa33f603af4-59fa0b"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::rs_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GMMA::Major::K, GMMA::Major::K>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L86)

<a id="type-654aa33f603af4-fa2d1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L88)

<a id="type-654aa33f603af4-7f3602"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L89)

<a id="type-654aa33f603af4-c0824d"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAutoCarveout<sizeof(typename EpilogueOp::SharedStorage)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L97)

<a id="type-654aa33f603af4-bf6507"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x192x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L123)

<a id="type-58935fa86a03ef"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-58935fa86a03ef-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag.cu#L69)

<a id="type-58935fa86a03ef-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag.cu#L73)

<a id="type-58935fa86a03ef-dbafcc"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag.cu#L75)

<a id="type-58935fa86a03ef-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_EVTDAG`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag.cu#L105)

<a id="type-42cfac2380ca31"></a> **`sm90_gemm_f8_f8_f32_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-42cfac2380ca31-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L90)

<a id="type-71f5995bb720d8"></a> **`sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-71f5995bb720d8-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L73)

<a id="type-71f5995bb720d8-236c6d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_epilogue / 128x128x128_1x4x1_ScaledLinCombPerRowBiasEltAct`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L106)

<a id="type-71f5995bb720d8-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L141)

<a id="type-71f5995bb720d8-9911b4"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, float, float, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L142)

<a id="type-26b8ea0f511ebd"></a> **`sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-26b8ea0f511ebd-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L73)

<a id="type-26b8ea0f511ebd-236c6d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_epilogue / 128x128x128_1x4x1_ScaledLinCombPerRowBiasEltAct`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L106)

<a id="type-26b8ea0f511ebd-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L141)

<a id="type-26b8ea0f511ebd-9911b4"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, float, float, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L142)

<a id="type-ebbb254e1599d1"></a> **`sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-ebbb254e1599d1-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-ebbb254e1599d1-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-ebbb254e1599d1-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L89)

<a id="type-ebbb254e1599d1-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L111)

<a id="type-ebbb254e1599d1-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L157)

<a id="type-ebbb254e1599d1-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L203)

<a id="type-ebbb254e1599d1-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L252)

<a id="type-509deedc2cb108"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-509deedc2cb108-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L67)

<a id="type-509deedc2cb108-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L71)

<a id="type-509deedc2cb108-b9ea57"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L73)

<a id="type-509deedc2cb108-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_AuxLoadF16_RowMajor`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L105)

<a id="type-509deedc2cb108-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_aux_load.cu#L236)

<a id="type-13246c857f9b35"></a> **`sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-13246c857f9b35-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-13246c857f9b35-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-13246c857f9b35-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-13246c857f9b35-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-13246c857f9b35-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-13246c857f9b35-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-13246c857f9b35-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-ee22d272452d66"></a> **`sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-ee22d272452d66-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L64)

<a id="type-ee22d272452d66-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L65)

<a id="type-ee22d272452d66-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L90)

<a id="type-ee22d272452d66-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L112)

<a id="type-ee22d272452d66-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L158)

<a id="type-ee22d272452d66-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L203)

<a id="type-ee22d272452d66-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L252)

<a id="type-8efa1c890bebf9"></a> **`sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-8efa1c890bebf9-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_cooperative / 128x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L85)

<a id="type-daef7127d17b31"></a> **`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-daef7127d17b31-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L88)

<a id="type-a646ff7ca1a2fe"></a> **`sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a646ff7ca1a2fe-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-a646ff7ca1a2fe-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-a646ff7ca1a2fe-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-a646ff7ca1a2fe-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L112)

<a id="type-a646ff7ca1a2fe-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L159)

<a id="type-a646ff7ca1a2fe-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L206)

<a id="type-a646ff7ca1a2fe-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L256)

<a id="type-c9f607804659dd"></a> **`sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c9f607804659dd-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L63)

<a id="type-c9f607804659dd-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-c9f607804659dd-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L88)

<a id="type-c9f607804659dd-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L109)

<a id="type-c9f607804659dd-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L154)

<a id="type-c9f607804659dd-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L199)

<a id="type-c9f607804659dd-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L248)

<a id="type-8d8df8241c5eba"></a> **`sm90_gemm_f8_f8_bf16_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-8d8df8241c5eba-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L90)

<a id="type-b76a351298fa88"></a> **`sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-b76a351298fa88-60b76b"></a> `TileShape_MNK` 的形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L67)

<a id="type-b76a351298fa88-236c6d"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L90)

<a id="type-c4267be03ed6f8"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c4267be03ed6f8-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag.cu#L69)

<a id="type-c4267be03ed6f8-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag.cu#L73)

<a id="type-c4267be03ed6f8-dbafcc"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag.cu#L75)

<a id="type-c4267be03ed6f8-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_EVTDAG`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_dag.cu#L105)

<a id="type-800173f86dff08"></a> **`sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-800173f86dff08-bf6507"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L96)

<a id="type-93bcd301adb3e3"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-93bcd301adb3e3-236c6d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L87)

<a id="type-e1f2d72fa22b39"></a> **`sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e1f2d72fa22b39-fc67ff"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L64)

<a id="type-e1f2d72fa22b39-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L65)

<a id="type-e1f2d72fa22b39-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L89)

<a id="type-e1f2d72fa22b39-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L111)

<a id="type-e1f2d72fa22b39-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L157)

<a id="type-e1f2d72fa22b39-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L203)

<a id="type-e1f2d72fa22b39-a29d03"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L252)

<a id="type-16a9f09fd8ce68"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-16a9f09fd8ce68-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L69)

<a id="type-16a9f09fd8ce68-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L73)

<a id="type-16a9f09fd8ce68-dbafcc"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L75)

<a id="type-16a9f09fd8ce68-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_EVTDAG`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L105)

<a id="type-c3817d3ced7ed1"></a> **`sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c3817d3ced7ed1-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized / 128x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L85)

<a id="type-35bb644bebb82c"></a> **`sm90_gemm_bf16_bf16_bf16_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-35bb644bebb82c-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16t_bf16n_tensor_op_gmma_f32 / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L85)

<a id="type-19d7e597814148"></a> **`sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-19d7e597814148-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-19d7e597814148-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-19d7e597814148-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-19d7e597814148-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-19d7e597814148-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-19d7e597814148-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-19d7e597814148-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-f7458a4d5839a1"></a> **`sm90_gemm_f8_f8_f32_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-f7458a4d5839a1-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L90)

<a id="type-1f09620dbaea76"></a> **`sm90_gemm_f8_f8_bf16_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-1f09620dbaea76-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L90)

<a id="type-523b7d5d4aedd7"></a> **`sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-523b7d5d4aedd7-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-523b7d5d4aedd7-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-523b7d5d4aedd7-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-523b7d5d4aedd7-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-523b7d5d4aedd7-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-523b7d5d4aedd7-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-523b7d5d4aedd7-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-090db6f7df1950"></a> **`sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-090db6f7df1950-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L66)

<a id="type-090db6f7df1950-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L93)

<a id="type-090db6f7df1950-c26e27"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L112)

<a id="type-124ea157fec27b"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_reduce`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-124ea157fec27b-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_reduce.cu#L68)

<a id="type-124ea157fec27b-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_RowReduce`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_reduce.cu#L96)

<a id="type-f43c075ca9291d"></a> **`sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-f43c075ca9291d-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-f43c075ca9291d-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-f43c075ca9291d-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-f43c075ca9291d-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-f43c075ca9291d-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-f43c075ca9291d-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-f43c075ca9291d-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-4cb7dbe479be66"></a> **`sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-4cb7dbe479be66-6899c4"></a> `TileShape_MNK` 的形状在该实例绑定为 64×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L73)

<a id="type-4cb7dbe479be66-236c6d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16t_tensor_op_gmma_f32_epilogue / 64x128x128_ScaledLinCombPerRowBiasEltAct`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L106)

<a id="type-4cb7dbe479be66-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L141)

<a id="type-4cb7dbe479be66-8d6c7f"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, bfloat16_t, bfloat16_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L142)

<a id="type-a3572adafd6382"></a> **`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a3572adafd6382-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L88)

<a id="type-645979d2194fc0"></a> **`sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-645979d2194fc0-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized / 128x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L86)

<a id="type-d6537e7acfadf0"></a> **`sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-d6537e7acfadf0-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L86)

<a id="type-f5cf7c69024ef6"></a> **`sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-f5cf7c69024ef6-fc67ff"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L64)

<a id="type-f5cf7c69024ef6-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L65)

<a id="type-f5cf7c69024ef6-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L89)

<a id="type-f5cf7c69024ef6-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L112)

<a id="type-f5cf7c69024ef6-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L159)

<a id="type-f5cf7c69024ef6-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L206)

<a id="type-f5cf7c69024ef6-a29d03"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L256)

<a id="type-a41fbd42bcbb4a"></a> **`sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a41fbd42bcbb4a-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L67)

<a id="type-a41fbd42bcbb4a-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L68)

<a id="type-a41fbd42bcbb4a-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L92)

<a id="type-a41fbd42bcbb4a-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L114)

<a id="type-a41fbd42bcbb4a-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L160)

<a id="type-a41fbd42bcbb4a-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L206)

<a id="type-a41fbd42bcbb4a-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L255)

<a id="type-9ac601c0a8dd38"></a> **`sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-9ac601c0a8dd38-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-9ac601c0a8dd38-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-9ac601c0a8dd38-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-9ac601c0a8dd38-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-9ac601c0a8dd38-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-9ac601c0a8dd38-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-9ac601c0a8dd38-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-8a65346d3dfde6"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-8a65346d3dfde6-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast.cu#L68)

<a id="type-8a65346d3dfde6-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast.cu#L72)

<a id="type-8a65346d3dfde6-dbafcc"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast.cu#L74)

<a id="type-8a65346d3dfde6-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_RowBroadcastF16`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_row_broadcast.cu#L101)

<a id="type-c6618d8fc8d6df"></a> **`sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c6618d8fc8d6df-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L67)

<a id="type-c6618d8fc8d6df-6baac7"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L94)

<a id="type-c6618d8fc8d6df-c26e27"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L115)

[返回SM90 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
