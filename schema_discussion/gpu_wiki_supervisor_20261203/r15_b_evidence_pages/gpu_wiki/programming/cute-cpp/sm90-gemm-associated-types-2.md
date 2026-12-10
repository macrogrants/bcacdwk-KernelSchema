# SM90 gemm · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-94f7f82c04331b"></a> **`sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-94f7f82c04331b-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L66)

<a id="type-94f7f82c04331b-a39e13"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_2,_1,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L85)

<a id="type-94f7f82c04331b-59fa0b"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::rs_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GMMA::Major::K, GMMA::Major::K>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L86)

<a id="type-94f7f82c04331b-fa2d1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L88)

<a id="type-94f7f82c04331b-7f3602"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L89)

<a id="type-94f7f82c04331b-c0824d"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAutoCarveout<sizeof(typename EpilogueOp::SharedStorage)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L97)

<a id="type-94f7f82c04331b-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L123)

<a id="type-64630213d78289"></a> **`sm90_gemm_f8_f8_f8_tensor_op_fp32_evt`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-64630213d78289-6899c4"></a> `TileShape_MNK` 的形状在该实例绑定为 64×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L73)

<a id="type-64630213d78289-236c6d"></a> `SM90_Device_Gemm_f8t_f8n_f8t_tensor_op_gmma_f32_persistent_epilogue / 64x128x128_1x1x1_ScaledLinCombPerRowBiasEltAct`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L106)

<a id="type-64630213d78289-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L141)

<a id="type-64630213d78289-33c25f"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, float_e4m3_t, float_e4m3_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L142)

<a id="type-386eb13e3797cd"></a> **`sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-386eb13e3797cd-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32 / 128x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L86)

<a id="type-25ae3b1f2405fb"></a> **`sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-25ae3b1f2405fb-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L86)

<a id="type-3dda463d0d09b6"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3dda463d0d09b6-236c6d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized / 64x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L87)

<a id="type-c16ac744603bee"></a> **`sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c16ac744603bee-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L66)

<a id="type-c16ac744603bee-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L67)

<a id="type-c16ac744603bee-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L91)

<a id="type-c16ac744603bee-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L112)

<a id="type-c16ac744603bee-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-c16ac744603bee-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L202)

<a id="type-c16ac744603bee-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L250)

<a id="type-383f2a6dbc155d"></a> **`sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-383f2a6dbc155d-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L64)

<a id="type-383f2a6dbc155d-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L65)

<a id="type-383f2a6dbc155d-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L90)

<a id="type-383f2a6dbc155d-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L112)

<a id="type-383f2a6dbc155d-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L158)

<a id="type-383f2a6dbc155d-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L203)

<a id="type-383f2a6dbc155d-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L252)

<a id="type-89644f33ce238f"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_reduce`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-89644f33ce238f-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_reduce.cu#L68)

<a id="type-89644f33ce238f-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_RowReduce`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_reduce.cu#L96)

<a id="type-e6d9af556ef71c"></a> **`sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e6d9af556ef71c-fc67ff"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L63)

<a id="type-e6d9af556ef71c-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L64)

<a id="type-e6d9af556ef71c-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L88)

<a id="type-e6d9af556ef71c-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L109)

<a id="type-e6d9af556ef71c-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L154)

<a id="type-e6d9af556ef71c-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L199)

<a id="type-e6d9af556ef71c-a29d03"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L247)

<a id="type-0b991349c75a24"></a> **`sm90_gemm_f8_f8_f8_tensor_op_fp32_evt`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-0b991349c75a24-6899c4"></a> `TileShape_MNK` 的形状在该实例绑定为 64×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L73)

<a id="type-0b991349c75a24-236c6d"></a> `SM90_Device_Gemm_f8t_f8n_f8t_tensor_op_gmma_f32_persistent_epilogue / 64x128x128_1x1x1_ScaledLinCombPerRowBiasEltAct`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L106)

<a id="type-0b991349c75a24-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L141)

<a id="type-0b991349c75a24-33c25f"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, float_e4m3_t, float_e4m3_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L142)

<a id="type-faae3b41b89e9d"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_reduce`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-faae3b41b89e9d-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_reduce.cu#L68)

<a id="type-faae3b41b89e9d-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_RowReduce`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_reduce.cu#L96)

<a id="type-35a440f871448f"></a> **`sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-35a440f871448f-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L63)

<a id="type-35a440f871448f-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-35a440f871448f-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L88)

<a id="type-35a440f871448f-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L109)

<a id="type-35a440f871448f-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L154)

<a id="type-35a440f871448f-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L199)

<a id="type-35a440f871448f-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L248)

<a id="type-aefc38fbd435a8"></a> **`sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-aefc38fbd435a8-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L66)

<a id="type-aefc38fbd435a8-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L67)

<a id="type-aefc38fbd435a8-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L91)

<a id="type-aefc38fbd435a8-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L112)

<a id="type-aefc38fbd435a8-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-aefc38fbd435a8-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L202)

<a id="type-aefc38fbd435a8-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L250)

<a id="type-edf188824692c4"></a> **`sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-edf188824692c4-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L63)

<a id="type-edf188824692c4-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-edf188824692c4-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L88)

<a id="type-edf188824692c4-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L109)

<a id="type-edf188824692c4-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L154)

<a id="type-edf188824692c4-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L199)

<a id="type-edf188824692c4-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L248)

<a id="type-8d044fcc31a1fa"></a> **`sm90_gemm_f8_f8_f8_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-8d044fcc31a1fa-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L95)

<a id="type-9b370845f45a3b"></a> **`sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-9b370845f45a3b-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-9b370845f45a3b-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-9b370845f45a3b-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L89)

<a id="type-9b370845f45a3b-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L112)

<a id="type-9b370845f45a3b-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L159)

<a id="type-9b370845f45a3b-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L206)

<a id="type-9b370845f45a3b-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L256)

<a id="type-fbaf461f64ce64"></a> **`sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-fbaf461f64ce64-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-fbaf461f64ce64-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-fbaf461f64ce64-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L89)

<a id="type-fbaf461f64ce64-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L112)

<a id="type-fbaf461f64ce64-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L158)

<a id="type-fbaf461f64ce64-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L204)

<a id="type-fbaf461f64ce64-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L253)

<a id="type-34ef79a87df5dd"></a> **`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-34ef79a87df5dd-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L88)

<a id="type-a38bbab5781f0c"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a38bbab5781f0c-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast.cu#L68)

<a id="type-a38bbab5781f0c-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast.cu#L72)

<a id="type-a38bbab5781f0c-dbafcc"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast.cu#L74)

<a id="type-a38bbab5781f0c-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_RowBroadcastF16`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast.cu#L101)

<a id="type-9d15f5c1fffbb8"></a> **`sm90_gemm_s8_s8_s8_alignx_tensor_op_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-9d15f5c1fffbb8-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32 / 128x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L86)

<a id="type-30052177484f75"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-30052177484f75-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L65)

<a id="type-30052177484f75-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_ReLU`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L93)

<a id="type-30052177484f75-f4204c"></a> 回写路径 `EpilogueSchedule` 在此特化采用 `epilogue::TmaWarpSpecializedCooperativeBiasElementwise< epilogue::thread::ReLu, half_t, plus, StoreT, float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L118)

<a id="type-c5f11b740c3ba6"></a> **`sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c5f11b740c3ba6-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L64)

<a id="type-c5f11b740c3ba6-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L65)

<a id="type-c5f11b740c3ba6-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L89)

<a id="type-c5f11b740c3ba6-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L111)

<a id="type-c5f11b740c3ba6-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L157)

<a id="type-c5f11b740c3ba6-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L203)

<a id="type-c5f11b740c3ba6-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L252)

<a id="type-eae20f90d14d10"></a> **`sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-eae20f90d14d10-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-eae20f90d14d10-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-eae20f90d14d10-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-eae20f90d14d10-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-eae20f90d14d10-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-eae20f90d14d10-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-eae20f90d14d10-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-81aebfa697088c"></a> **`sm90_gemm_tf32_tf32_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-81aebfa697088c-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_f32 / 64x128x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32.cu#L83)

<a id="type-47936893480fe3"></a> **`sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-47936893480fe3-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L67)

<a id="type-47936893480fe3-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L68)

<a id="type-47936893480fe3-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L92)

<a id="type-47936893480fe3-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L114)

<a id="type-47936893480fe3-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L160)

<a id="type-47936893480fe3-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L206)

<a id="type-47936893480fe3-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L255)

<a id="type-5fc07422ba9232"></a> **`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-5fc07422ba9232-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L88)

<a id="type-da17ac5e6567ff"></a> **`sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-da17ac5e6567ff-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-da17ac5e6567ff-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-da17ac5e6567ff-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L89)

<a id="type-da17ac5e6567ff-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L112)

<a id="type-da17ac5e6567ff-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L158)

<a id="type-da17ac5e6567ff-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L204)

<a id="type-da17ac5e6567ff-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L253)

<a id="type-3e5f6e0d6e36b0"></a> **`sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3e5f6e0d6e36b0-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-3e5f6e0d6e36b0-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-3e5f6e0d6e36b0-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L90)

<a id="type-3e5f6e0d6e36b0-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L112)

<a id="type-3e5f6e0d6e36b0-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L158)

<a id="type-3e5f6e0d6e36b0-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L204)

<a id="type-3e5f6e0d6e36b0-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L253)

<a id="type-39fc8bf646e9f8"></a> **`sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-39fc8bf646e9f8-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L86)

<a id="type-c9399102169bf4"></a> **`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c9399102169bf4-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L88)

<a id="type-08ed632850e374"></a> **`sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-08ed632850e374-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align2_tensor_op_gmma_f32 / 128x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32.cu#L85)

<a id="type-3ccfeac8143187"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3ccfeac8143187-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L65)

<a id="type-3ccfeac8143187-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_ReLU`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L93)

<a id="type-3ccfeac8143187-f4204c"></a> 回写路径 `EpilogueSchedule` 在此特化采用 `epilogue::TmaWarpSpecializedCooperativeBiasElementwise< epilogue::thread::ReLu, half_t, plus, StoreT, float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_bias_elementwise.cu#L118)

<a id="type-31c66dc0e9120c"></a> **`sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-31c66dc0e9120c-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L63)

<a id="type-31c66dc0e9120c-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-31c66dc0e9120c-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L88)

<a id="type-31c66dc0e9120c-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L109)

<a id="type-31c66dc0e9120c-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L154)

<a id="type-31c66dc0e9120c-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L199)

<a id="type-31c66dc0e9120c-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L247)

<a id="type-df214e27860e2b"></a> **`sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-df214e27860e2b-60b76b"></a> `TileShape_MNK` 的形状在该实例绑定为 64×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L67)

<a id="type-df214e27860e2b-236c6d"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_tensor_op_gmma_rs_ws_f32 / 64x128x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_tensor_op_f32_gmma_rs_cluster_warpspecialized.cu#L90)

<a id="type-78448ce18d5ece"></a> **`sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-78448ce18d5ece-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L63)

<a id="type-78448ce18d5ece-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-78448ce18d5ece-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L88)

<a id="type-78448ce18d5ece-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L109)

<a id="type-78448ce18d5ece-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L154)

<a id="type-78448ce18d5ece-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L199)

<a id="type-78448ce18d5ece-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L247)

<a id="type-19a5aa2cb87420"></a> **`sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-19a5aa2cb87420-fc67ff"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L64)

<a id="type-19a5aa2cb87420-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L65)

<a id="type-19a5aa2cb87420-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L89)

<a id="type-19a5aa2cb87420-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L111)

<a id="type-19a5aa2cb87420-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L157)

<a id="type-19a5aa2cb87420-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L203)

<a id="type-19a5aa2cb87420-a29d03"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L252)

<a id="type-e6a8f45fb03eb2"></a> **`sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e6a8f45fb03eb2-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_pingpong / 128x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L85)

<a id="type-387a1ee4ee52f7"></a> **`sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-387a1ee4ee52f7-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_cooperative / 128x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L86)

<a id="type-0cbbb47d3ca955"></a> **`sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-0cbbb47d3ca955-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-0cbbb47d3ca955-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-0cbbb47d3ca955-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-0cbbb47d3ca955-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-0cbbb47d3ca955-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-0cbbb47d3ca955-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-0cbbb47d3ca955-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-05ff959cbb9e89"></a> **`sm90_gemm_f16_f16_f16_alignx_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-05ff959cbb9e89-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_align4_tensor_op_gmma_f32 / 128x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L88)

<a id="type-00ba0db74a82f5"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-00ba0db74a82f5-236c6d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized / 64x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L87)

<a id="type-88e65c687f36e4"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_bias_elementwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-88e65c687f36e4-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_bias_elementwise.cu#L65)

<a id="type-88e65c687f36e4-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_ReLU`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_bias_elementwise.cu#L93)

<a id="type-1df1047758e85c"></a> **`sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-1df1047758e85c-bf6507"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L96)

<a id="type-94a18ae6b9a35e"></a> **`sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-94a18ae6b9a35e-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L66)

<a id="type-94a18ae6b9a35e-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L93)

<a id="type-94a18ae6b9a35e-c26e27"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L112)

<a id="type-5f11220902cb76"></a> **`sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-5f11220902cb76-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative / 128x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L86)

<a id="type-4aa557004bb1b1"></a> **`sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-4aa557004bb1b1-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L86)

<a id="type-3e4f6a38f2894d"></a> **`sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3e4f6a38f2894d-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized_pingpong / 128x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L85)

<a id="type-9d673f40f50a56"></a> **`sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-9d673f40f50a56-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L66)

<a id="type-9d673f40f50a56-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L67)

<a id="type-9d673f40f50a56-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L91)

<a id="type-9d673f40f50a56-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L112)

<a id="type-9d673f40f50a56-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L157)

<a id="type-9d673f40f50a56-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L202)

<a id="type-9d673f40f50a56-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L251)

<a id="type-d73ff5c00890d6"></a> **`sm90_gemm_s8_s8_s8_alignx_tensor_op_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-d73ff5c00890d6-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32 / 128x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L86)

<a id="type-a608f577a3850a"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a608f577a3850a-236c6d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized / 64x128x64_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L87)

<a id="type-b8c042e123d2c7"></a> **`sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-b8c042e123d2c7-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-b8c042e123d2c7-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-b8c042e123d2c7-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-b8c042e123d2c7-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-b8c042e123d2c7-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-b8c042e123d2c7-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-b8c042e123d2c7-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-a97bda8daecdef"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a97bda8daecdef-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L69)

<a id="type-a97bda8daecdef-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L73)

<a id="type-a97bda8daecdef-dbafcc"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L75)

<a id="type-a97bda8daecdef-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_EVTDAG`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_dag.cu#L105)

<a id="type-d49eac3940b489"></a> **`sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-d49eac3940b489-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-d49eac3940b489-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-d49eac3940b489-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-d49eac3940b489-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-d49eac3940b489-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-d49eac3940b489-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-d49eac3940b489-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-d9962096686b08"></a> **`sm90_gemm_f16_f16_f16_tensor_op`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-d9962096686b08-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32 / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L86)

<a id="type-408a9c8adbed6c"></a> **`sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-408a9c8adbed6c-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L66)

<a id="type-408a9c8adbed6c-a39e13"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_2,_1,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L85)

<a id="type-408a9c8adbed6c-59fa0b"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::rs_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GMMA::Major::K, GMMA::Major::K>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L86)

<a id="type-408a9c8adbed6c-fa2d1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L88)

<a id="type-408a9c8adbed6c-7f3602"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L89)

<a id="type-408a9c8adbed6c-c0824d"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAutoCarveout<sizeof(typename EpilogueOp::SharedStorage)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L97)

<a id="type-408a9c8adbed6c-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L123)

<a id="type-8c74d51f92796d"></a> **`sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-8c74d51f92796d-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L67)

<a id="type-8c74d51f92796d-6baac7"></a> `SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L94)

<a id="type-8c74d51f92796d-c26e27"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L115)

<a id="type-5650c88f6eeb2e"></a> **`sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-5650c88f6eeb2e-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-5650c88f6eeb2e-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-5650c88f6eeb2e-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L90)

<a id="type-5650c88f6eeb2e-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L112)

<a id="type-5650c88f6eeb2e-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L158)

<a id="type-5650c88f6eeb2e-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L204)

<a id="type-5650c88f6eeb2e-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm90_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L253)

<a id="type-e29fce5fc53132"></a> **`sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e29fce5fc53132-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-e29fce5fc53132-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-e29fce5fc53132-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L89)

<a id="type-e29fce5fc53132-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L111)

<a id="type-e29fce5fc53132-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L157)

<a id="type-e29fce5fc53132-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L203)

<a id="type-e29fce5fc53132-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv3d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L252)

<a id="type-c654bbe6bed415"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c654bbe6bed415-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L66)

<a id="type-c654bbe6bed415-236c6d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L89)

<a id="type-c654bbe6bed415-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L106)

<a id="type-ab444854d59864"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-ab444854d59864-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast.cu#L68)

<a id="type-ab444854d59864-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast.cu#L72)

<a id="type-ab444854d59864-dbafcc"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast.cu#L74)

<a id="type-ab444854d59864-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_cooperative_epilogue / 256x128x64_2x2x1_RowBroadcastF16`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative_row_broadcast.cu#L101)

<a id="type-24c0da20c17291"></a> **`sm90_gemm_f16_f16_f16_tensor_op`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-24c0da20c17291-1ece8c"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32 / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L86)

<a id="type-fe2051a3a8f902"></a> **`sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-fe2051a3a8f902-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L63)

<a id="type-fe2051a3a8f902-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-fe2051a3a8f902-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L88)

<a id="type-fe2051a3a8f902-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L109)

<a id="type-fe2051a3a8f902-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L154)

<a id="type-fe2051a3a8f902-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L199)

<a id="type-fe2051a3a8f902-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L248)

<a id="type-899780a2f807da"></a> **`sm90_gemm_bf16_bf16_bf16_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-899780a2f807da-1ece8c"></a> `SM90_Device_Gemm_bf16t_bf16t_bf16n_tensor_op_gmma_f32 / 64x128x64`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L85)

<a id="type-d3cdd293ed5864"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-d3cdd293ed5864-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load.cu#L68)

<a id="type-d3cdd293ed5864-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load.cu#L72)

<a id="type-d3cdd293ed5864-b9ea57"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, half_t, half_t, EpilogueSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load.cu#L74)

<a id="type-d3cdd293ed5864-236c6d"></a> `SM90_Device_Gemm_f16t_f16n_f32t_tensor_op_gmma_f32_persistent_epilogue / 128x128x64_2x2x1_AuxLoadF16_RowMajor`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong_aux_load.cu#L106)

<a id="type-a6168ec57066f5"></a> **`sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a6168ec57066f5-208129"></a> `TileShape_MNK` 的形状在该实例绑定为 128×192×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L66)

<a id="type-a6168ec57066f5-a39e13"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_2,_1,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L85)

<a id="type-a6168ec57066f5-59fa0b"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::rs_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GMMA::Major::K, GMMA::Major::K>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L86)

<a id="type-a6168ec57066f5-fa2d1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L88)

<a id="type-a6168ec57066f5-7f3602"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L89)

<a id="type-a6168ec57066f5-c0824d"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAutoCarveout<sizeof(typename EpilogueOp::SharedStorage)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L97)

<a id="type-a6168ec57066f5-bf6507"></a> `SM90_Device_Gemm_f16t_f16n_f32n_tensor_op_gmma_f32_cooperative / 128x192x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f32_tensor_op_f32_rs_cluster_warpspecialized_cooperative.cu#L123)

<a id="type-6483e128ee9390"></a> **`sm90_gett_f16_f16_f16_tensor_op`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-6483e128ee9390-be18bd"></a> 坐标步长 `BatModeStrides` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L67)

<a id="type-6483e128ee9390-71bb67"></a> `RowModeStridesA` 的步幅描述在该实例绑定为 `Stride<int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L69)

<a id="type-6483e128ee9390-36eb08"></a> `RedModeStrides` 的步幅描述在该实例绑定为 `Stride<_1, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L70)

<a id="type-6483e128ee9390-f099ff"></a> `ColModeStridesB` 的步幅描述在该实例绑定为 `Stride<int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L72)

<a id="type-6483e128ee9390-6ccd94"></a> `RowModeStridesC` 的步幅描述在该实例绑定为 `Stride<_1, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L74)

<a id="type-6483e128ee9390-312621"></a> `ColModeStridesC` 的步幅描述在该实例绑定为 `Stride<int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L75)

<a id="type-6483e128ee9390-6714b0"></a> `TileShape` 的形状在该实例绑定为 `Shape<Shape<_8, _8>, Shape<_8, _8>, Shape<_8, _8>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L82)

<a id="type-6483e128ee9390-c1b6f5"></a> `SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16 / 8x8x8x8x8x8`。 GEMM kernel 在此以问题形状 `Shape<Shape<int,int>, Shape<int,int>, Shape<int,int>, int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L104)

<a id="type-93db5345ae1725"></a> **`sm90_gemm_f8_f8_f8_tensor_op_fp32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-93db5345ae1725-bf6507"></a> `SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32 / 64x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `EpilogueOp` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L95)

<a id="type-c9191a2b70fd93"></a> **`sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c9191a2b70fd93-1ece8c"></a> `SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_pingpong / 128x128x128`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L86)

<a id="type-df1cc0fe5be166"></a> **`sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-df1cc0fe5be166-1ece8c"></a> `SM90_Device_Gemm_tf32t_tf32n_f32n_align4_tensor_op_gmma_f32_warpspecialized / 128x64x32`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_tf32_tf32_f32_alignx_tensor_op_f32_warpspecialized.cu#L85)

<a id="type-73d05008314be1"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-73d05008314be1-c689d1"></a> `TileShape_MNK` 的形状在该实例绑定为 64×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L66)

<a id="type-73d05008314be1-236c6d"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_persistent / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L89)

<a id="type-73d05008314be1-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L108)

<a id="type-73d05008314be1-cf2999"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L109)

<a id="type-73d05008314be1-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L401)

<a id="type-73d05008314be1-12b95c"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_64,_128>,Stride<_1,_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L746)

<a id="type-73d05008314be1-85ff21"></a> `TileShapeS2R` 的形状在该实例绑定为 64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L747)

<a id="type-73d05008314be1-608551"></a> `TileShape_MNK` 的形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L787)

<a id="type-73d05008314be1-61a79c"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_64,_2>,_64>,Stride<Stride<_1,_4096>,_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L792)

<a id="type-73d05008314be1-ced37d"></a> `TileShapeS2R` 的形状在该实例绑定为 128×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L793)

<a id="type-73d05008314be1-b7b1f9"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_64,Shape<_64,_2>>,Stride<_64,Stride<_1,_4096>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L840)

<a id="type-73d05008314be1-2d4891"></a> `TileShapeS2R` 的形状在该实例绑定为 8×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L841)

<a id="type-73d05008314be1-0bd774"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_128,_64>,Stride<_64,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L886)

<a id="type-73d05008314be1-8921e9"></a> `TileShapeS2R` 的形状在该实例绑定为 16×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_pingpong.cu#L887)

<a id="type-6a6788d2014d6d"></a> **`sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-6a6788d2014d6d-fe3839"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L64)

<a id="type-6a6788d2014d6d-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L65)

<a id="type-6a6788d2014d6d-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L89)

<a id="type-6a6788d2014d6d-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L111)

<a id="type-6a6788d2014d6d-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L157)

<a id="type-6a6788d2014d6d-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L203)

<a id="type-6a6788d2014d6d-1c1c3b"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L252)

<a id="type-fcfc02b8205616"></a> **`sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-fcfc02b8205616-6899c4"></a> `TileShape_MNK` 的形状在该实例绑定为 64×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L73)

<a id="type-fcfc02b8205616-236c6d"></a> `SM90_Device_Gemm_e4m3t_e4m3n_bf16t_tensor_op_gmma_f32_epilogue / 64x128x128_ScaledLinCombPerRowBiasEltAct`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L106)

<a id="type-fcfc02b8205616-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L141)

<a id="type-fcfc02b8205616-8d6c7f"></a> 回写路径 `EpilogueDescriptor` 在此特化采用 `epilogue::collective::detail::EpilogueDescriptor< TileShape_MNK, EpilogueTileType, bfloat16_t, bfloat16_t, EpilogueSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L142)

<a id="type-ee22b83a53262f"></a> **`sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-ee22b83a53262f-e87509"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L64)

<a id="type-ee22b83a53262f-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L65)

<a id="type-ee22b83a53262f-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L89)

<a id="type-ee22b83a53262f-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L111)

<a id="type-ee22b83a53262f-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L157)

<a id="type-ee22b83a53262f-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L204)

<a id="type-ee22b83a53262f-7adbce"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, Shape<_64>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm90_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L253)

<a id="type-e008d23c4293a7"></a> **`sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e008d23c4293a7-fc67ff"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_64, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L64)

<a id="type-e008d23c4293a7-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L65)

<a id="type-e008d23c4293a7-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L89)

<a id="type-e008d23c4293a7-3f0517"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L112)

<a id="type-e008d23c4293a7-7fe1e1"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L159)

<a id="type-e008d23c4293a7-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L206)

<a id="type-e008d23c4293a7-a29d03"></a> `TileShapeMNK` 的形状在该实例绑定为 `Shape<_128, _64, Shape<_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L256)

<a id="type-321809cceabde0"></a> **`sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-321809cceabde0-2e4fe6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L67)

<a id="type-321809cceabde0-5232d0"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_cooperative_stream_k / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L90)

<a id="type-321809cceabde0-425170"></a> `TileShape_MNK` 的形状在该实例绑定为 256×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L109)

[返回SM90 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
