# SM90 gemm · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-3d08b8e7788e00"></a> **`sm90_gemm_f8_f8_f32_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3d08b8e7788e00-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L90)

<a id="type-cc85686e827638"></a> **`sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-cc85686e827638-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32 / 128x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L85)

<a id="type-6017893dd94c10"></a> **`sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-6017893dd94c10-bf6507"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L96)

<a id="type-4f9365ccd4b46c"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-4f9365ccd4b46c-c689d1"></a> `TileShape_MNK` 的形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L66)

<a id="type-4f9365ccd4b46c-236c6d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L89)

<a id="type-4f9365ccd4b46c-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L108)

<a id="type-4f9365ccd4b46c-cf2999"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L109)

<a id="type-4f9365ccd4b46c-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L401)

<a id="type-4f9365ccd4b46c-12b95c"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_64,_128>,Stride<_1,_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L746)

<a id="type-4f9365ccd4b46c-85ff21"></a> `TileShapeS2R` 的形状在该实例绑定为 64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L747)

<a id="type-4f9365ccd4b46c-608551"></a> `TileShape_MNK` 的形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L787)

<a id="type-4f9365ccd4b46c-61a79c"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_64,_2>,_64>,Stride<Stride<_1,_4096>,_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L792)

<a id="type-4f9365ccd4b46c-ced37d"></a> `TileShapeS2R` 的形状在该实例绑定为 128×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L793)

<a id="type-4f9365ccd4b46c-b7b1f9"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_64,Shape<_64,_2>>,Stride<_64,Stride<_1,_4096>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L840)

<a id="type-4f9365ccd4b46c-2d4891"></a> `TileShapeS2R` 的形状在该实例绑定为 8×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L841)

<a id="type-4f9365ccd4b46c-0bd774"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_128,_64>,Stride<_64,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L886)

<a id="type-4f9365ccd4b46c-8921e9"></a> `TileShapeS2R` 的形状在该实例绑定为 16×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L887)

<a id="type-7a7da4bec1d3f4"></a> **`sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-7a7da4bec1d3f4-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_cooperative / 128x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L86)

<a id="type-91a2224ad35e48"></a> **`sm90_gemm_tf32_tf32_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-91a2224ad35e48-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_f32 / 64x128x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L83)

<a id="type-6ffb0f1102f98c"></a> **`sm90_gett_f16_f16_f16_tensor_op`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-6ffb0f1102f98c-be18bd"></a> 坐标步长 `BatModeStrides` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L67)

<a id="type-6ffb0f1102f98c-71bb67"></a> `RowModeStridesA` 的步幅描述在该实例绑定为 `Stride<int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L69)

<a id="type-6ffb0f1102f98c-36eb08"></a> `RedModeStrides` 的步幅描述在该实例绑定为 `Stride<_1, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L70)

<a id="type-6ffb0f1102f98c-f099ff"></a> `ColModeStridesB` 的步幅描述在该实例绑定为 `Stride<int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L72)

<a id="type-6ffb0f1102f98c-6ccd94"></a> `RowModeStridesC` 的步幅描述在该实例绑定为 `Stride<_1, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L74)

<a id="type-6ffb0f1102f98c-312621"></a> `ColModeStridesC` 的步幅描述在该实例绑定为 `Stride<int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L75)

<a id="type-6ffb0f1102f98c-6714b0"></a> `TileShape` 的形状在该实例绑定为 `Shape<Shape<_8, _8>, Shape<_8, _8>, Shape<_8, _8>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L82)

<a id="type-6ffb0f1102f98c-c1b6f5"></a> `SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16 / 8x8x8x8x8x8`。 GEMM kernel 在此以问题形状 `Shape<Shape<int,int>, Shape<int,int>, Shape<int,int>, int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L104)

<a id="type-af0a9825807430"></a> **`sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-af0a9825807430-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L86)

<a id="type-02a19c25e5ce8e"></a> **`sm90_gemm_s8_s8_s8_tensor_op_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-02a19c25e5ce8e-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L85)

<a id="type-35d6f5d05673e3"></a> **`sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-35d6f5d05673e3-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L64)

<a id="type-35d6f5d05673e3-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L65)

<a id="type-35d6f5d05673e3-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L89)

<a id="type-35d6f5d05673e3-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L111)

<a id="type-35d6f5d05673e3-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L157)

<a id="type-35d6f5d05673e3-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L203)

<a id="type-35d6f5d05673e3-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L252)

<a id="type-a7fc2631ea96a4"></a> **`sm90_gemm_f32_f32_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a7fc2631ea96a4-236c6d"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32 / 64x128x32_1x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L86)

<a id="type-143a1aa9232787"></a> **`sm90_gemm_f8_f8_f8_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 (!((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ == 0)))`。

<a id="type-143a1aa9232787-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_e4m3`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L804)

<a id="type-6fa06c76c62fc4"></a> **`sm90_gemm_f8_f8_f8_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 (!((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ == 0)))`。

<a id="type-6fa06c76c62fc4-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128_aux_tensor_e4m3`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L804)

<a id="type-713bae51e9adc0"></a> **`sm90_gemm_f8_f8_f32_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 defined(CUTE_SM90_EXTENDED_MMA_SHAPES_ENABLED)`。

<a id="type-713bae51e9adc0-4cc457"></a> `TileMNK` 的形状在该实例绑定为 128×56×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L558)

<a id="type-713bae51e9adc0-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 128x56x128_tma_epilogue_fp8_fast_accum`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L580)

<a id="type-713bae51e9adc0-df79b2"></a> `TileMNK` 的形状在该实例绑定为 128×112×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L594)

<a id="type-a0f1d0a68a87d5"></a> **`sm90_gemm_f8_f8_f32_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 defined(CUTE_SM90_EXTENDED_MMA_SHAPES_ENABLED)`。

<a id="type-a0f1d0a68a87d5-4cc457"></a> `TileMNK` 的形状在该实例绑定为 128×56×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L558)

<a id="type-a0f1d0a68a87d5-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32 / 128x56x128_tma_epilogue_fp8_fast_accum`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L580)

<a id="type-a0f1d0a68a87d5-df79b2"></a> `TileMNK` 的形状在该实例绑定为 128×112×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L594)

<a id="type-d67769992d0a95"></a> **`sm90_sparse_gemm_s8_s8_s32_tensor_op_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-d67769992d0a95-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L64)

<a id="type-d67769992d0a95-236c6d"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L87)

<a id="type-d67769992d0a95-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L142)

<a id="type-d67769992d0a95-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L181)

<a id="type-aa838c0bbb0c28"></a> **`sm90_sparse_gemm_f16_f16_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-aa838c0bbb0c28-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L64)

<a id="type-aa838c0bbb0c28-236c6d"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32 / 128x128x64_1x1x1_warpspecialized`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L87)

<a id="type-aa838c0bbb0c28-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L181)

<a id="type-aa838c0bbb0c28-d5d275"></a> `TileShape` 的形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L220)

<a id="type-7df335dde572d8"></a> **`sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-7df335dde572d8-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L64)

<a id="type-7df335dde572d8-236c6d"></a> `SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32 / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L87)

<a id="type-7df335dde572d8-d5d275"></a> `TileShape` 的形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L142)

<a id="type-7df335dde572d8-349184"></a> `TileShape` 的形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L181)

<a id="type-3af1553955cb45"></a> **`sm90_sparse_gemm_f16_f16_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-3af1553955cb45-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L64)

<a id="type-3af1553955cb45-236c6d"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32 / 128x128x64_1x1x1_warpspecialized`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L87)

<a id="type-3af1553955cb45-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L181)

<a id="type-3af1553955cb45-d5d275"></a> `TileShape` 的形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L220)

<a id="type-da5c8d7b32715b"></a> **`sm90_sparse_gemm_f8_f8_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-da5c8d7b32715b-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L64)

<a id="type-da5c8d7b32715b-236c6d"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L87)

<a id="type-da5c8d7b32715b-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L181)

<a id="type-da5c8d7b32715b-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L259)

<a id="type-48f6974daadc1c"></a> **`sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-48f6974daadc1c-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L64)

<a id="type-48f6974daadc1c-236c6d"></a> `SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32 / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L87)

<a id="type-48f6974daadc1c-d5d275"></a> `TileShape` 的形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L142)

<a id="type-48f6974daadc1c-349184"></a> `TileShape` 的形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L181)

<a id="type-58d3d1d7d5617e"></a> **`sm90_sparse_gemm_s8_s8_s32_tensor_op_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-58d3d1d7d5617e-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L64)

<a id="type-58d3d1d7d5617e-236c6d"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L87)

<a id="type-58d3d1d7d5617e-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L142)

<a id="type-58d3d1d7d5617e-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L181)

<a id="type-f95b89e351ac24"></a> **`sm90_sparse_gemm_f8_f8_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-f95b89e351ac24-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L64)

<a id="type-f95b89e351ac24-236c6d"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L87)

<a id="type-f95b89e351ac24-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L181)

<a id="type-f95b89e351ac24-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L259)

<a id="type-f106105080f285"></a> **`sm90_gemm_stream_k_scheduler`**。条件 `编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)`。

<a id="type-f106105080f285-f7658e"></a> `ProblemShape_MNKL` 的形状在该实例绑定为 `Shape<int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L48)

<a id="type-cf45b9e795c7bf"></a> **`sm90_gemm_stream_k_scheduler`**。条件 `编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)`。

<a id="type-cf45b9e795c7bf-f7658e"></a> `ProblemShape_MNKL` 的形状在该实例绑定为 `Shape<int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_stream_k_scheduler.cu#L48)

<a id="type-062f747303291d"></a> **`::CutlassSegmentGEMMSM90Run`**。条件 `编译分支 FLASHINFER_GEMM_GROUP_GEMM_SM90_CUH_，条件分支 (std::is_same_v<WEIGHT_LAYOUT, cutlass::layout::RowMajor> && sizeof(DTypeIn) == 1)，前项的 else 分支`。

<a id="type-062f747303291d-fdc24d"></a> tile 几何 `TileShape` 在此特化采用 `typename std::conditional<is_fp8, Shape<_256, _128, _128>, Shape<_128, _128, _128>>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L90)

<a id="type-062f747303291d-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L94)

<a id="type-062f747303291d-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_sm90.cuh#L113)

<a id="type-052114f89305a1"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-052114f89305a1-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L53)

<a id="type-052114f89305a1-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L57)

<a id="type-052114f89305a1-76a827"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<4, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L58)

<a id="type-052114f89305a1-28cb52"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, arch::Sm90>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L62)

<a id="type-052114f89305a1-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L76)

<a id="type-1e6c5ce135c82b"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-1e6c5ce135c82b-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L53)

<a id="type-1e6c5ce135c82b-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L57)

<a id="type-1e6c5ce135c82b-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L58)

<a id="type-1e6c5ce135c82b-28cb52"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, arch::Sm90>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L62)

<a id="type-1e6c5ce135c82b-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L76)

<a id="type-3dd6520d2affd3"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3dd6520d2affd3-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L53)

<a id="type-3dd6520d2affd3-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L57)

<a id="type-3dd6520d2affd3-76a827"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<4, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L58)

<a id="type-3dd6520d2affd3-28cb52"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, arch::Sm90>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L62)

<a id="type-3dd6520d2affd3-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L76)

<a id="type-82697b903c2561"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-82697b903c2561-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L53)

<a id="type-82697b903c2561-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L57)

<a id="type-82697b903c2561-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L58)

<a id="type-82697b903c2561-28cb52"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, arch::Sm90>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L62)

<a id="type-82697b903c2561-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L76)

<a id="type-1c7eca789b9c34"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-1c7eca789b9c34-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L53)

<a id="type-1c7eca789b9c34-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L57)

<a id="type-1c7eca789b9c34-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L58)

<a id="type-1c7eca789b9c34-28cb52"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, arch::Sm90>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L62)

<a id="type-1c7eca789b9c34-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L76)

<a id="type-3f8dee554a40f2"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3f8dee554a40f2-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L53)

<a id="type-3f8dee554a40f2-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L57)

<a id="type-3f8dee554a40f2-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L58)

<a id="type-3f8dee554a40f2-28cb52"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, arch::Sm90>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L62)

<a id="type-3f8dee554a40f2-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L76)

<a id="type-bdf3bbcaa47184"></a> **`::fixup`**。

<a id="type-bdf3bbcaa47184-98c06b"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<NumThreadsPerWarpGroup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L415)

<a id="type-34cebc9f68abb0"></a> **`::fixup`**。

<a id="type-34cebc9f68abb0-98c06b"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<NumThreadsPerWarpGroup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L400)

<a id="type-37a69935518987"></a> **`::fixup`**。

<a id="type-37a69935518987-98c06b"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<NumThreadsPerWarpGroup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L413)

<a id="type-1787b9da69c49d"></a> **`::fixup`**。

<a id="type-1787b9da69c49d-98c06b"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<NumThreadsPerWarpGroup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L415)

<a id="type-4b0fbc8371a68f"></a> **`::fixup`**。

<a id="type-4b0fbc8371a68f-98c06b"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<NumThreadsPerWarpGroup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L416)

<a id="type-83d57121052ebb"></a> **`::fixup`**。

<a id="type-83d57121052ebb-98c06b"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<NumThreadsPerWarpGroup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L416)

<a id="type-17e366e2245888"></a> **`::fixup_helper`**。

<a id="type-17e366e2245888-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L468)

<a id="type-a0792530e00584"></a> **`::fixup_helper`**。

<a id="type-a0792530e00584-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L453)

<a id="type-319e042166648f"></a> **`::fixup_helper`**。

<a id="type-319e042166648f-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L466)

<a id="type-6b7ef358487221"></a> **`::fixup_helper`**。

<a id="type-6b7ef358487221-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L468)

<a id="type-8a433d75638051"></a> **`::fixup_helper`**。

<a id="type-8a433d75638051-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L469)

<a id="type-63ce87149b7ab4"></a> **`::fixup_helper`**。

<a id="type-63ce87149b7ab4-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L469)

<a id="type-879451e26934a5"></a> **`::groupwise_test`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-879451e26934a5-38614b"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, SFAMajor, SFBMajor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L81)

<a id="type-879451e26934a5-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L82)

<a id="type-879451e26934a5-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L83)

<a id="type-879451e26934a5-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L106)

<a id="type-d6c066acaa3381"></a> **`::groupwise_test`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-d6c066acaa3381-38614b"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, SFAMajor, SFBMajor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L81)

<a id="type-d6c066acaa3381-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L82)

<a id="type-d6c066acaa3381-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L83)

<a id="type-d6c066acaa3381-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L106)

<a id="type-6968b89d2d6319"></a> **`::launch_gemm_bf16xfp32_kernel`**。

<a id="type-6968b89d2d6319-89c4be"></a> 矩阵原子类型 `MMA_ATOM` 在此特化采用 `std::conditional_t<kTileM == 64, SM90_64x64x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::K>, SM90_64x16x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::K>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/gemm/sm90/gemm_bf16xfp32.cu#L448)

<a id="type-6e7f3f49663405"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-6e7f3f49663405-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L491)

<a id="type-6932f1faf3a0ca"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-6932f1faf3a0ca-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L495)

<a id="type-01aae9ac8af9f3"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-01aae9ac8af9f3-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L473)

<a id="type-30c8ab1e0aa2fb"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-30c8ab1e0aa2fb-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L491)

<a id="type-f3ccbaee929c43"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-f3ccbaee929c43-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L500)

<a id="type-8068d22fbc5b7e"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-8068d22fbc5b7e-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L500)

<a id="type-8f0122304da375"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-8f0122304da375-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L486)

<a id="type-3b5acc8292d09b"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-3b5acc8292d09b-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L495)

<a id="type-f9dc72cf56bb5c"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-f9dc72cf56bb5c-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L482)

<a id="type-fc91733c5fa09a"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-fc91733c5fa09a-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L486)

<a id="type-764fa5f683d949"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-764fa5f683d949-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L485)

<a id="type-32d01aafd7f0e6"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支`。

<a id="type-32d01aafd7f0e6-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L494)

<a id="type-e608e7fc6692e5"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (size(ClusterShape{}) > 1)，前项的 else 分支，条件分支 (should_prefetch)`。

<a id="type-e608e7fc6692e5-346419"></a> 同步对象 `ClusterSyncWithPrefetchBarrier` 随 `cutlass::arch` 的关联类型 `NamedBarrier` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L362)

<a id="type-d27b72528a89db"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (size(ClusterShape{}) > 1)，前项的 else 分支，条件分支 (should_prefetch)`。

<a id="type-d27b72528a89db-346419"></a> 同步对象 `ClusterSyncWithPrefetchBarrier` 随 `cutlass::arch` 的关联类型 `NamedBarrier` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L362)

<a id="type-7be25a774a3bf1"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (size(ClusterShape{}) > 1)，前项的 else 分支，条件分支 (should_prefetch)`。

<a id="type-7be25a774a3bf1-346419"></a> 同步对象 `ClusterSyncWithPrefetchBarrier` 随 `cutlass::arch` 的关联类型 `NamedBarrier` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L362)

<a id="type-b0e4af519a6ffc"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (size(ClusterShape{}) > 1)，前项的 else 分支，条件分支 (should_prefetch)`。

<a id="type-b0e4af519a6ffc-346419"></a> 同步对象 `ClusterSyncWithPrefetchBarrier` 随 `cutlass::arch` 的关联类型 `NamedBarrier` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L362)

<a id="type-328c3caac51441"></a> **`::operator()`**。条件 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (size(ClusterShape{}) > 1)，前项的 else 分支，条件分支 (should_prefetch)`。

<a id="type-328c3caac51441-346419"></a> 同步对象 `ClusterSyncWithPrefetchBarrier` 随 `cutlass::arch` 的关联类型 `NamedBarrier` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L362)

<a id="type-c81054d586a015"></a> **`::separate_reduction`**。

<a id="type-c81054d586a015-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L563)

<a id="type-e82817bae52f70"></a> **`::separate_reduction`**。

<a id="type-e82817bae52f70-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L548)

<a id="type-75df37addcb726"></a> **`::separate_reduction`**。

<a id="type-75df37addcb726-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L561)

<a id="type-bad282a62c1a93"></a> **`::separate_reduction`**。

<a id="type-bad282a62c1a93-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L563)

<a id="type-448d5eca4e8fa5"></a> **`::separate_reduction`**。

<a id="type-448d5eca4e8fa5-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L564)

<a id="type-419a0cb37e3644"></a> **`::separate_reduction`**。

<a id="type-419a0cb37e3644-adc366"></a> 累加器表示 `AccumulatorArrayT` 在此特化采用 `Array<typename FrgTensorC::value_type, size(FrgTensorC{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L564)

<a id="type-c0e641488c6044"></a> **`::sm90_bf16_gemm_impl`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-c0e641488c6044-49c8f3"></a> 矩阵原子类型 `WGMMA` 在此特化采用 `typename mma::sm90::BF16MMASelector<BLOCK_N, kMajorA, kMajorB>::type`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L60)

<a id="type-c0e641488c6044-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bf16_gemm.cuh#L61)

<a id="type-4ea37c6f4f7fe7"></a> **`::sm90_bmn_bnk_mn_gemm_impl`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-4ea37c6f4f7fe7-5579e7"></a> 矩阵原子类型 `WGMMA` 在此特化采用 `typename mma::sm90::BF16MMASelector<BLOCK_N>::type`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh#L32)

<a id="type-4ea37c6f4f7fe7-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm90_bmk_bnk_mn.cuh#L33)

<a id="type-513554b0ef56f5"></a> **`::sm90_dispatch_epilogue_schedules`**。

<a id="type-513554b0ef56f5-14e773"></a> 回写路径 `EpilogueScheduleType` 在此特化采用 `conditional_t<size<0>(CTAShape{}) == Int<64>{}, epilogue::TmaWarpSpecialized, epilogue::TmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template_sm90.h#L49)

<a id="type-1d04b66d1d872a"></a> **`::sm90_dispatch_gemm_to_cutlass`**。

<a id="type-1d04b66d1d872a-f57c06"></a> `_Ktile` 的编译期表示在该实例绑定为 `Int<Ktile>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template_sm90.h#L205)

<a id="type-95f2cbd7c57e79"></a> **`::sm90_dispatch_mainloop_schedules`**。条件 `条件分支 (tile_shapes_supported)`。

<a id="type-95f2cbd7c57e79-efc754"></a> 任务分发或静态调度 `KernelScheduleType` 在此特化采用 `conditional_t<size<0>(CTAShape{}) == Int<64>{}, gemm::KernelTmaWarpSpecializedPingpong, gemm::KernelTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template_sm90.h#L116)

[返回SM90 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
