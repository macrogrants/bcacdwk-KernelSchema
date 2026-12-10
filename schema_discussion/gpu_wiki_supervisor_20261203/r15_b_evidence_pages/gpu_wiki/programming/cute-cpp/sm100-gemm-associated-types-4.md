# SM100 gemm · 构建器与关联类型（4）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-4761bcef39a25e"></a> **`sm100_conv2d_dgrad_implicit_gemm_f8_f8_bf16_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4761bcef39a25e-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f8_f8_bf16_tensorop_f32.cu#L92)

<a id="type-89986f358ac3e3"></a> **`sm100_gemm_f16_f16_f32_tensor_op_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-89986f358ac3e3-236c6d"></a> `SM100_Device_Gemm_f16t_f16t_f32_void_f16n_tensor_op / 128x256x64_1x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_tensor_op_f32.cu#L84)

<a id="type-25cbd07c5f48a7"></a> **`sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-25cbd07c5f48a7-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-7dfd7ed07ce199"></a> **`sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7dfd7ed07ce199-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-fb94bf06df44f5"></a> **`sm100_conv2d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fb94bf06df44f5-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32.cu#L92)

<a id="type-31a2720758dcf7"></a> **`sm100_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-31a2720758dcf7-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-17053ad5bf3b43"></a> **`f6f4_f8_void_f32_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-17053ad5bf3b43-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L100)

<a id="type-17053ad5bf3b43-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L103)

<a id="type-17053ad5bf3b43-236c6d"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L146)

<a id="type-17053ad5bf3b43-9f9528"></a> `SM100Only_Device_Gemm_e2m3t_e5m2n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L220)

<a id="type-f8bc6cc09ede5f"></a> **`sm100_conv3d_dgrad_implicit_gemm_f8_f8_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f8bc6cc09ede5f-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f8_f8_f32_tensorop_f32.cu#L92)

<a id="type-743bcff8578f95"></a> **`mxf4_mxf6_f32_f16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-743bcff8578f95-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_nt_layout.cu#L96)

<a id="type-743bcff8578f95-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_nt_layout.cu#L99)

<a id="type-743bcff8578f95-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1n_ue8m0xe2m3t_f32_f16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_nt_layout.cu#L142)

<a id="type-27c68728c61776"></a> **`sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-27c68728c61776-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-57ce185afe8671"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-57ce185afe8671-08c9e3"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align8 / 64x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L85)

<a id="type-68c1784468237e"></a> **`sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-68c1784468237e-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-f4f9e9a38b2688"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_alignx_streamK`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f4f9e9a38b2688-5232d0"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4_StreamK / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx_streamK.cu#L85)

<a id="type-18cbe4a4bb917a"></a> **`sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-18cbe4a4bb917a-68e831"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L92)

<a id="type-1fd394aad8e18a"></a> **`sm100_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1fd394aad8e18a-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32_with_fusion.cu#L85)

<a id="type-75ac0447676ed2"></a> **`sm100_conv1d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-75ac0447676ed2-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv1d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-3f5a6997ccf2a1"></a> **`f16_f16_void_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3f5a6997ccf2a1-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L70)

<a id="type-3f5a6997ccf2a1-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L73)

<a id="type-3f5a6997ccf2a1-9f9528"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 64x64x64_4x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L119)

<a id="type-3f5a6997ccf2a1-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L145)

<a id="type-3f5a6997ccf2a1-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L148)

<a id="type-3f5a6997ccf2a1-236c6d"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32t_tensor_op_f32 / 64x128x64_1x4x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L191)

<a id="type-1f7eae4f8a9240"></a> **`sm100_sp_gemm_f16_f16_f32_f32_f32_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1f7eae4f8a9240-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L56)

<a id="type-1f7eae4f8a9240-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L57)

<a id="type-1f7eae4f8a9240-5232d0"></a> `SM100_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_1cta_f32_streamk / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L84)

<a id="type-1f7eae4f8a9240-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L98)

<a id="type-1f7eae4f8a9240-89ee70"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L99)

<a id="type-16158a790d726f"></a> **`sm100_conv1d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-16158a790d726f-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-680ee8b37f9354"></a> **`sm100_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-680ee8b37f9354-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-eea573b25dd589"></a> **`sm100_conv3d_dgrad_implicit_gemm_f8_f8_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-eea573b25dd589-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f8_f8_f32_tensorop_f32.cu#L92)

<a id="type-0f6d33c0af8aaa"></a> **`sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0f6d33c0af8aaa-68e831"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device_3x/wgrad/sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L92)

<a id="type-deb5e1fb873fa9"></a> **`f16_f16_void_f32_narrow_mma_n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-deb5e1fb873fa9-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L77)

<a id="type-deb5e1fb873fa9-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L80)

<a id="type-deb5e1fb873fa9-236c6d"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 64x8x64_2x2x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L117)

<a id="type-2111b619b7b08a"></a> **`sm100_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2111b619b7b08a-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32_with_fusion.cu#L85)

<a id="type-b0ead14c1151dc"></a> **`sm100_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b0ead14c1151dc-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L92)

<a id="type-c8d0ff1873ab1a"></a> **`sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c8d0ff1873ab1a-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L85)

<a id="type-c8d0ff1873ab1a-83024c"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_1sm_f16_ptr_array / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L109)

<a id="type-c8d0ff1873ab1a-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L259)

<a id="type-3cf3d6cf80821d"></a> **`f16_f16_void_f32_narrow_mma_n`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3cf3d6cf80821d-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L77)

<a id="type-3cf3d6cf80821d-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L80)

<a id="type-3cf3d6cf80821d-236c6d"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 64x8x64_2x2x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L117)

<a id="type-37a3eb47068435"></a> **`f8_f6f4_void_f32_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-37a3eb47068435-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L99)

<a id="type-37a3eb47068435-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L102)

<a id="type-37a3eb47068435-9f9528"></a> `SM100Only_Device_Gemm_e4m3n_e2m3t_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L148)

<a id="type-37a3eb47068435-236c6d"></a> `SM100Only_Device_Gemm_e5m2n_e3m2t_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L220)

<a id="type-b631f2fa342347"></a> **`sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b631f2fa342347-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L85)

<a id="type-b631f2fa342347-2f6d57"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L109)

<a id="type-b631f2fa342347-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L201)

<a id="type-0b70e1c92711a9"></a> **`sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0b70e1c92711a9-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-8736f62248a12f"></a> **`mxf6_mxf6_void_bf16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8736f62248a12f-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_tn_layout.cu#L96)

<a id="type-8736f62248a12f-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_tn_layout.cu#L99)

<a id="type-8736f62248a12f-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m3t_ue8m0xe2m3n_void_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_tn_layout.cu#L142)

<a id="type-ae51db059bd039"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ae51db059bd039-65b78f"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L86)

<a id="type-ae51db059bd039-2f6d57"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_group / 64x128x128_1x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L97)

<a id="type-ae51db059bd039-16f5f2"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L132)

<a id="type-99c44484436b5f"></a> **`sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-99c44484436b5f-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-052c770ebdcb8e"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-052c770ebdcb8e-08c9e3"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align8 / 64x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L85)

<a id="type-a7753e8c9797ae"></a> **`mxf8_mxf4_f16_bf16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a7753e8c9797ae-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_tn_layout.cu#L96)

<a id="type-a7753e8c9797ae-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_tn_layout.cu#L99)

<a id="type-a7753e8c9797ae-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe4m3t_ue8m0xe2m1n_f16_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf4_f16_bf16_tn_layout.cu#L142)

<a id="type-b04949c21a8720"></a> **`mxf8_mxf8_void_f8_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b04949c21a8720-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_nt_layout.cu#L95)

<a id="type-b04949c21a8720-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_nt_layout.cu#L98)

<a id="type-b04949c21a8720-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe5m2n_ue8m0xe5m2t_void_f8t_bstensorop_f32 / 128x128x128_1x2x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_nt_layout.cu#L141)

<a id="type-7c12536b577dff"></a> **`sm100_sp_gemm_f16_f16_f32_f32_f32_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 0`。

<a id="type-7c12536b577dff-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L311)

<a id="type-7c12536b577dff-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L312)

<a id="type-7c12536b577dff-26137a"></a> `SM100_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_1cta_f32_linearized / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::LinearizedScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L339)

<a id="type-7c12536b577dff-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L353)

<a id="type-7c12536b577dff-89ee70"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L354)

<a id="type-a27e84f249beb4"></a> **`sm100_sp_gemm_f16_f16_f32_f32_f32_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)，编译分支 0`。

<a id="type-a27e84f249beb4-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L311)

<a id="type-a27e84f249beb4-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L312)

<a id="type-a27e84f249beb4-26137a"></a> `SM100_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_1cta_f32_linearized / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::LinearizedScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L339)

<a id="type-a27e84f249beb4-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L353)

<a id="type-a27e84f249beb4-89ee70"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_sparse_tensorop_gemm/sm100_sp_gemm_f16_f16_f32_f32_f32_streamk.cu#L354)

<a id="type-96e7a4563b23c4"></a> **`::AccumulatorPipelineState fixup`**。条件 `条件分支 (ForceDataParallel)，前项的 else 分支，条件分支 (cute::is_tmem_v<AccEngine>)，前项的 else 分支`。

<a id="type-96e7a4563b23c4-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L714)

<a id="type-62a30a95d1b664"></a> **`::AccumulatorPipelineState fixup`**。条件 `条件分支 (ForceDataParallel)，前项的 else 分支，条件分支 (cute::is_tmem_v<AccEngine>)，前项的 else 分支`。

<a id="type-62a30a95d1b664-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L714)

<a id="type-abd2c4590d2256"></a> **`::AccumulatorPipelineState fixup`**。条件 `条件分支 (ForceDataParallel)，前项的 else 分支，条件分支 (cute::is_tmem_v<AccEngine>)，前项的 else 分支`。

<a id="type-abd2c4590d2256-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L674)

<a id="type-f854208ee057fb"></a> **`::AccumulatorPipelineState fixup`**。条件 `条件分支 (ForceDataParallel)，前项的 else 分支，条件分支 (cute::is_tmem_v<AccEngine>)，前项的 else 分支`。

<a id="type-f854208ee057fb-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L682)

<a id="type-61e836383caef6"></a> **`::AccumulatorPipelineState fixup`**。条件 `条件分支 (ForceDataParallel)，前项的 else 分支，条件分支 (cute::is_tmem_v<AccEngine>)，前项的 else 分支`。

<a id="type-61e836383caef6-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L714)

<a id="type-bdde135d491515"></a> **`::AccumulatorPipelineState fixup`**。条件 `条件分支 (ForceDataParallel)，前项的 else 分支，条件分支 (cute::is_tmem_v<AccEngine>)，前项的 else 分支`。

<a id="type-bdde135d491515-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L720)

<a id="type-27cb6c7d5213e9"></a> **`::AccumulatorPipelineState tmem_fixup`**。

<a id="type-27cb6c7d5213e9-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L943)

<a id="type-4d338e6e98e5ed"></a> **`::AccumulatorPipelineState tmem_fixup`**。

<a id="type-4d338e6e98e5ed-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L943)

<a id="type-7e6c97a3c90dd5"></a> **`::AccumulatorPipelineState tmem_fixup`**。

<a id="type-7e6c97a3c90dd5-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L903)

<a id="type-0ad4703bdcf945"></a> **`::AccumulatorPipelineState tmem_fixup`**。

<a id="type-0ad4703bdcf945-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L915)

<a id="type-81025ea3d71fe9"></a> **`::AccumulatorPipelineState tmem_fixup`**。

<a id="type-81025ea3d71fe9-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L943)

<a id="type-6384ad3418adff"></a> **`::AccumulatorPipelineState tmem_fixup`**。

<a id="type-6384ad3418adff-b6804e"></a> 同步对象 `BarrierManager` 在此特化采用 `NamedBarrierManager<ThreadsForFixup, Offset, MaxNumNamedBarriers>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L949)

<a id="type-f9d560ae72a65d"></a> **`::CutlassFP8GroupwiseScaledGroupGEMMSM100`**。条件 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM100_CUH_`。

<a id="type-f9d560ae72a65d-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L118)

<a id="type-f9d560ae72a65d-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L119)

<a id="type-f9d560ae72a65d-75f71e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `std::conditional_t<MmaSM == 1, gemm::KernelPtrArrayTmaWarpSpecializedBlockwise1SmSm100, gemm::KernelPtrArrayTmaWarpSpecializedBlockwise2SmSm100>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L130)

<a id="type-f9d560ae72a65d-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L143)

<a id="type-2737af52664429"></a> **`::CutlassGroupwiseScaledGEMMSM100`**。条件 `编译分支 FLASHINFER_GEMM_GROUPWISE_SM100_CUH_`。

<a id="type-2737af52664429-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm100.cuh#L79)

<a id="type-2737af52664429-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm100.cuh#L81)

<a id="type-2737af52664429-d7f086"></a> GEMM kernel 在此以问题形状 `Shape<int, int, int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm100.cuh#L97)

<a id="type-7b32d036f7e7f6"></a> **`::CutlassGroupwiseScaledGEMMSM100LowLatency`**。条件 `编译分支 FLASHINFER_GEMM_GROUPWISE_SM100_CUH_`。

<a id="type-7b32d036f7e7f6-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm100.cuh#L211)

<a id="type-7b32d036f7e7f6-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm100.cuh#L212)

<a id="type-7b32d036f7e7f6-719c45"></a> GEMM kernel 在此以问题形状 `/*ProblemShapeOrThreadblockMma_=*/Shape<int, int, int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm100.cuh#L231)

<a id="type-324852025fef53"></a> **`::CutlassMXFP4GroupwiseScaledGroupGEMMSM100`**。条件 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM100_CUH_`。

<a id="type-324852025fef53-81fb75"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `std::conditional_t<SwapAB, DTypeSFB, DTypeSFA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L106)

<a id="type-324852025fef53-0fe4b8"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `std::conditional_t<SwapAB, DTypeSFA, DTypeSFB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L117)

<a id="type-324852025fef53-3f6153"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `std::conditional_t<MmaSM == 1, gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf8f6f4Sm100, gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf8f6f4Sm100>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L157)

<a id="type-324852025fef53-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L170)

<a id="type-324852025fef53-9635cf"></a> 缩放表示 `ScaleConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L179)

<a id="type-324852025fef53-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L181)

<a id="type-324852025fef53-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L182)

<a id="type-23afaffdbfb5a5"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-23afaffdbfb5a5-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L52)

<a id="type-23afaffdbfb5a5-3fe98b"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<4, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L55)

<a id="type-23afaffdbfb5a5-635181"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<16, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L56)

<a id="type-23afaffdbfb5a5-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L60)

<a id="type-70434644719db9"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-70434644719db9-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L52)

<a id="type-70434644719db9-3fe98b"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<4, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L55)

<a id="type-70434644719db9-635181"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<16, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L56)

<a id="type-70434644719db9-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L60)

<a id="type-3f003bb34d1dbe"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3f003bb34d1dbe-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L52)

<a id="type-3f003bb34d1dbe-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L55)

<a id="type-3f003bb34d1dbe-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L56)

<a id="type-3f003bb34d1dbe-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L60)

<a id="type-3f003bb34d1dbe-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L74)

<a id="type-3f003bb34d1dbe-310121"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `detail::type_erased_dynamic_float6_unpacksmem_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L96)

<a id="type-3f003bb34d1dbe-317557"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementAMmaRaw>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L100)

<a id="type-3e3ca308cbc81e"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3e3ca308cbc81e-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L52)

<a id="type-3e3ca308cbc81e-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L55)

<a id="type-3e3ca308cbc81e-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L56)

<a id="type-3e3ca308cbc81e-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L60)

<a id="type-3e3ca308cbc81e-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L74)

<a id="type-a2230c2a074ef2"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a2230c2a074ef2-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L52)

<a id="type-a2230c2a074ef2-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L55)

<a id="type-a2230c2a074ef2-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L56)

<a id="type-a2230c2a074ef2-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L60)

<a id="type-a2230c2a074ef2-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L74)

<a id="type-a2230c2a074ef2-310121"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `detail::type_erased_dynamic_float6_unpacksmem_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L96)

<a id="type-a2230c2a074ef2-317557"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementAMmaRaw>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L100)

<a id="type-575bc106305411"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-575bc106305411-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L52)

<a id="type-575bc106305411-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L55)

<a id="type-575bc106305411-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L56)

<a id="type-575bc106305411-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L60)

<a id="type-575bc106305411-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L74)

<a id="type-46c4ea385d0fe6"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-46c4ea385d0fe6-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L52)

<a id="type-46c4ea385d0fe6-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L55)

<a id="type-46c4ea385d0fe6-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L56)

<a id="type-46c4ea385d0fe6-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L60)

<a id="type-46c4ea385d0fe6-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L74)

<a id="type-46c4ea385d0fe6-43a7ab"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `detail::type_erased_dynamic_float4_unpacksmem_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L96)

<a id="type-46c4ea385d0fe6-317557"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementAMmaRaw>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L100)

<a id="type-afdacc3684d5da"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-afdacc3684d5da-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L52)

<a id="type-afdacc3684d5da-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L55)

<a id="type-afdacc3684d5da-76a827"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<4, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L56)

<a id="type-afdacc3684d5da-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L60)

<a id="type-afdacc3684d5da-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L74)

<a id="type-cd189817965b93"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-cd189817965b93-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L52)

<a id="type-cd189817965b93-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L55)

<a id="type-cd189817965b93-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L56)

<a id="type-cd189817965b93-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L60)

<a id="type-cd189817965b93-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L74)

<a id="type-462a1957b30957"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-462a1957b30957-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L52)

<a id="type-462a1957b30957-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L55)

<a id="type-462a1957b30957-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L56)

<a id="type-462a1957b30957-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L60)

<a id="type-462a1957b30957-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L74)

<a id="type-97010efe3ea6d4"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-97010efe3ea6d4-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L52)

<a id="type-97010efe3ea6d4-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L55)

<a id="type-97010efe3ea6d4-76a827"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<4, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L56)

<a id="type-97010efe3ea6d4-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L60)

<a id="type-97010efe3ea6d4-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L74)

<a id="type-95b1401fab17ff"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-95b1401fab17ff-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L52)

<a id="type-95b1401fab17ff-e1fee0"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L55)

<a id="type-95b1401fab17ff-974537"></a> 元素或操作数表示 `ElementEMma` 在此特化采用 `sparse_elem<8, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L56)

<a id="type-95b1401fab17ff-66757f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel:: StructuredSparseCompressor<Shape<int, int, int, int>, ElementA, LayoutATag, Sm1xxSparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L60)

<a id="type-95b1401fab17ff-0a8b9d"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L74)

<a id="type-95b1401fab17ff-43a7ab"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `detail::type_erased_dynamic_float4_unpacksmem_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L96)

<a id="type-95b1401fab17ff-317557"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `sparse_elem<2, ElementAMmaRaw>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L100)

<a id="type-034a7c0a8f55fa"></a> **`::fixup`**。

<a id="type-034a7c0a8f55fa-ba875c"></a> 同步对象 `BarrierManager` 在此特化采用 `SyncManager<detail::SyncwarpSync, NumThreadsPerWarp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L609)

<a id="type-a5967a9bf5f964"></a> **`::fixup`**。

<a id="type-a5967a9bf5f964-ba875c"></a> 同步对象 `BarrierManager` 在此特化采用 `SyncManager<detail::SyncwarpSync, NumThreadsPerWarp>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L609)

<a id="type-db3d684200a58d"></a> **`::fixup`**。

<a id="type-db3d684200a58d-ba875c"></a> 同步对象 `BarrierManager` 在此特化采用 `SyncManager<detail::SyncwarpSync, NumThreadsPerWarp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L569)

<a id="type-08d5bb2fd9d714"></a> **`::fixup`**。

<a id="type-08d5bb2fd9d714-ba875c"></a> 同步对象 `BarrierManager` 在此特化采用 `SyncManager<detail::SyncwarpSync, NumThreadsPerWarp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L577)

<a id="type-d78a52c60abcdb"></a> **`::fixup`**。

<a id="type-d78a52c60abcdb-ba875c"></a> 同步对象 `BarrierManager` 在此特化采用 `SyncManager<detail::SyncwarpSync, NumThreadsPerWarp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L609)

<a id="type-2238343383c9b3"></a> **`::fixup`**。

<a id="type-2238343383c9b3-ba875c"></a> 同步对象 `BarrierManager` 在此特化采用 `SyncManager<detail::SyncwarpSync, NumThreadsPerWarp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L615)

<a id="type-4115379596506c"></a> **`::genericBf16GemmKernelLauncherSm100`**。

<a id="type-4115379596506c-14a554"></a> 元素或操作数表示 `ElementOutput_` 在此特化采用 `typename platform::conditional<platform::is_same<T, half>::value, half_t, T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L82)

<a id="type-4115379596506c-ab1a6d"></a> `TileShape` 的形状在该实例绑定为 `Shape<Int<CTA_M_ * SMTypeAdapter<XSM_>::Scale>, Int<CTA_N_>, Int<CTA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L105)

<a id="type-4115379596506c-92f55f"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `typename SMTypeAdapter<XSM_>::MainloopSchedule`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L110)

<a id="type-4115379596506c-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L111)

<a id="type-4115379596506c-82ade1"></a> GEMM kernel 在此以问题形状 `Shape<int, int, int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L125)

<a id="type-090c596550d0e2"></a> **`::genericBf16GemmKernelLauncherSm100`**。条件 `编译分支 ENABLE_BF16`。

<a id="type-090c596550d0e2-c85516"></a> 元素或操作数表示 `ElementOutput` 在此特化采用 `typename platform::conditional< platform::is_same<ElementOutput_, __nv_bfloat16>::value, bfloat16_t, ElementOutput_>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L86)

<a id="type-b6fc7bea2ad3e1"></a> **`::genericFp8GemmKernelLauncherSm100`**。

<a id="type-b6fc7bea2ad3e1-14a554"></a> 元素或操作数表示 `ElementOutput_` 在此特化采用 `typename platform::conditional<platform::is_same<T, half>::value, half_t, T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L94)

<a id="type-b6fc7bea2ad3e1-ab1a6d"></a> `TileShape` 的形状在该实例绑定为 `Shape<Int<CTA_M_ * SMTypeAdapter<XSM_>::Scale>, Int<CTA_N_>, Int<CTA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L123)

<a id="type-b6fc7bea2ad3e1-92f55f"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `typename SMTypeAdapter<XSM_>::MainloopSchedule`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L128)

<a id="type-b6fc7bea2ad3e1-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L129)

<a id="type-b6fc7bea2ad3e1-82ade1"></a> GEMM kernel 在此以问题形状 `Shape<int, int, int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L156)

<a id="type-b6fc7bea2ad3e1-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L171)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
