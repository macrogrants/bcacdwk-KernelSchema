# SM100 gemm · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-003bcac78421cd"></a> **`sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-003bcac78421cd-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu#L85)

<a id="type-003bcac78421cd-0abc2c"></a> 元素或操作数表示 `ElementSrc` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu#L241)

<a id="type-b821e1fa7144f0"></a> **`sm100_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-b821e1fa7144f0-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu#L85)

<a id="type-2c94357f49cda3"></a> **`sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-2c94357f49cda3-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L93)

<a id="type-b01aa580560fee"></a> **`sm100_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-b01aa580560fee-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu#L85)

<a id="type-0e6a235bc1396c"></a> **`sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-0e6a235bc1396c-bdd0c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta.cu#L96)

<a id="type-0e6a235bc1396c-236c6d"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_vector_alpha_beta / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta.cu#L107)

<a id="type-26004a32660244"></a> **`sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-26004a32660244-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu#L85)

<a id="type-26004a32660244-0abc2c"></a> 元素或操作数表示 `ElementSrc` 在此特化采用 `int8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu#L241)

<a id="type-2184f5ff2ac0dc"></a> **`sm100_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-2184f5ff2ac0dc-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L92)

<a id="type-20e8d60d3bfcd2"></a> **`sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-20e8d60d3bfcd2-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L93)

<a id="type-f3ea5600eb6da3"></a> **`sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-f3ea5600eb6da3-65b78f"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L88)

<a id="type-f3ea5600eb6da3-83024c"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L99)

<a id="type-f3ea5600eb6da3-16f5f2"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L243)

<a id="type-f2040c007e8ac5"></a> **`sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-f2040c007e8ac5-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu#L85)

<a id="type-43685b06479d3c"></a> **`sm100_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-43685b06479d3c-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L92)

<a id="type-0408e8c1b31255"></a> **`sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-0408e8c1b31255-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu#L85)

<a id="type-aa84afa0faa78e"></a> **`sm100_gemm_i8_i8_i8_tensor_op_s32_bias_relu`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-aa84afa0faa78e-bdd0c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_bias_relu.cu#L90)

<a id="type-aa84afa0faa78e-236c6d"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_bias_relu / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_bias_relu.cu#L101)

<a id="type-aa84afa0faa78e-823ea7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_bias_relu.cu#L254)

<a id="type-23b8fa3997140e"></a> **`sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && !defined(CUTLASS_SM100_FAMILY_ARCHS_ENABLED))`。

<a id="type-23b8fa3997140e-65b78f"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L88)

<a id="type-23b8fa3997140e-83024c"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L99)

<a id="type-23b8fa3997140e-16f5f2"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L243)

<a id="type-1b7da9f1639e85"></a> **`sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1b7da9f1639e85-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L85)

<a id="type-1b7da9f1639e85-2f6d57"></a> `SM100_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L109)

<a id="type-1b7da9f1639e85-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_group_gemm.cu#L201)

<a id="type-b7332d3ef42068"></a> **`sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b7332d3ef42068-fbf087"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `tuple<ElementA, TransformA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_2sm.cu#L65)

<a id="type-b7332d3ef42068-ba1988"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `tuple<ElementB, TransformB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_2sm.cu#L70)

<a id="type-b7332d3ef42068-236c6d"></a> `SM100_Device_Gemm_Planar_cbf16n_cbf16n_f32n_tensorop_2sm / 128x64x64_2x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_2sm.cu#L100)

<a id="type-b7332d3ef42068-5232d0"></a> `SM100_Device_Gemm_Planar_cbf16n_cbf16t_f32t_tensorop_2sm / 256x256x64_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_2sm.cu#L152)

<a id="type-9847e59aa3c6f7"></a> **`sm100_gemm_f32_f32_f32_simt_align1_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9847e59aa3c6f7-349184"></a> `TileShape` 的形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L76)

<a id="type-9847e59aa3c6f7-a59686"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayMultistage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L84)

<a id="type-9847e59aa3c6f7-83024c"></a> `SM100Only_Device_Gemm_f32n_f32t_f32t_simt_f32_align1_ptr_array / 128x128x16`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L117)

<a id="type-9847e59aa3c6f7-55e48b"></a> `TileShape` 的形状在该实例绑定为 64×256×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1_ptr_array.cu#L212)

<a id="type-ca4acdada11b54"></a> **`sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ca4acdada11b54-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-b9421ebf224e8e"></a> **`sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b9421ebf224e8e-f1c003"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `tuple<ElementA, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L73)

<a id="type-b9421ebf224e8e-654cf6"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `tuple<ElementB, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L74)

<a id="type-b9421ebf224e8e-c33b3e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L80)

<a id="type-b9421ebf224e8e-2f6d57"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 512x256x256_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L101)

<a id="type-b9421ebf224e8e-fb51c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L230)

<a id="type-5c2022d30528a2"></a> **`mxf8_mxf8_void_f8_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5c2022d30528a2-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_tn_layout.cu#L96)

<a id="type-5c2022d30528a2-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_tn_layout.cu#L99)

<a id="type-5c2022d30528a2-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe5m2t_ue8m0xe5m2n_void_f8t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf8_void_f8_tn_layout.cu#L142)

<a id="type-7ba3c934002b9f"></a> **`sm100_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7ba3c934002b9f-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-9e762f33f5a7c1"></a> **`sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9e762f33f5a7c1-fbf087"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `tuple<ElementA, TransformA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32.cu#L65)

<a id="type-9e762f33f5a7c1-ba1988"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `tuple<ElementB, TransformB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32.cu#L70)

<a id="type-9e762f33f5a7c1-236c6d"></a> `SM100_Device_Gemm_Planar_cf16n_cf16n_f32n_tensorop_1sm / 64x64x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32.cu#L100)

<a id="type-9e762f33f5a7c1-5232d0"></a> `SM100_Device_Gemm_Planar_cf16n_cf16t_f32t_tensorop_1sm / 512x512x64_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32.cu#L152)

<a id="type-b6932655c4105c"></a> **`nvf4_nvf4_bf16_bf16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b6932655c4105c-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16.cu#L95)

<a id="type-b6932655c4105c-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16.cu#L98)

<a id="type-b6932655c4105c-236c6d"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 128x128x256_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16.cu#L141)

<a id="type-540caff4d44068"></a> **`f8_f8_f16_f8_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-540caff4d44068-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L74)

<a id="type-540caff4d44068-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L77)

<a id="type-540caff4d44068-236c6d"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_e4m3t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L132)

<a id="type-540caff4d44068-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L270)

<a id="type-540caff4d44068-ec4348"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L271)

<a id="type-540caff4d44068-d695a0"></a> 全局内存映射 `GmemLayoutAux` 在此特化采用 `GmemLayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L272)

<a id="type-540caff4d44068-f98fe4"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L363)

<a id="type-36ed0af6319ee1"></a> **`mxf4_mxf8_bf16_bf16_tn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-36ed0af6319ee1-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_tn_layout.cu#L96)

<a id="type-36ed0af6319ee1-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_tn_layout.cu#L99)

<a id="type-36ed0af6319ee1-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe5m2n_bf16_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf8_bf16_bf16_tn_layout.cu#L142)

<a id="type-d0ab3167d31648"></a> **`mxf4_mxf6_f32_f16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d0ab3167d31648-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_nt_layout.cu#L96)

<a id="type-d0ab3167d31648-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_nt_layout.cu#L99)

<a id="type-d0ab3167d31648-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m1n_ue8m0xe2m3t_f32_f16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf4_mxf6_f32_f16_nt_layout.cu#L142)

<a id="type-a04b0fe4f52819"></a> **`f6f4_f6f4_void_f32_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a04b0fe4f52819-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L100)

<a id="type-a04b0fe4f52819-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L103)

<a id="type-a04b0fe4f52819-236c6d"></a> `SM100Only_Device_Gemm_e2m1n_e2m3t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L146)

<a id="type-a04b0fe4f52819-9f9528"></a> `SM100Only_Device_Gemm_e2m1n_e2m1t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L220)

<a id="type-5ad10c8ab73e26"></a> **`sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5ad10c8ab73e26-68e831"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L92)

<a id="type-30469794121b74"></a> **`sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-30469794121b74-fbf087"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `tuple<ElementA, TransformA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L69)

<a id="type-30469794121b74-ba1988"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `tuple<ElementB, TransformB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L74)

<a id="type-30469794121b74-0dbc3c"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmPlanarComplexSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L83)

<a id="type-30469794121b74-83024c"></a> `SM100_Device_Gemm_Planar_cf16t_cf16n_f32n_tensorop_ptr_array_1sm / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L107)

<a id="type-30469794121b74-0259a7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmPlanarComplexSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L193)

<a id="type-26ca8bb4670a38"></a> **`sm100_gemm_f32_f32_f32_simt_align1`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-26ca8bb4670a38-349184"></a> `TileShape` 的形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L76)

<a id="type-26ca8bb4670a38-236c6d"></a> `SM100Only_Device_Gemm_f32n_f32t_f32n_simt_f32_align1 / 128x128x16`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L115)

<a id="type-26ca8bb4670a38-639f73"></a> `TileShape` 的形状在该实例绑定为 64×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_simt_align1.cu#L208)

<a id="type-86757a3d948fa4"></a> **`f6f4_f8_void_f32_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-86757a3d948fa4-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L99)

<a id="type-86757a3d948fa4-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L102)

<a id="type-86757a3d948fa4-9f9528"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L148)

<a id="type-86757a3d948fa4-236c6d"></a> `SM100Only_Device_Gemm_e2m3n_e5m2t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L220)

<a id="type-a4c2a1283803d4"></a> **`sm100_conv2d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a4c2a1283803d4-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv2d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-8e535b18746a55"></a> **`sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8e535b18746a55-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-c154551af40700"></a> **`sm100_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c154551af40700-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L92)

<a id="type-400b8187b1aee8"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-400b8187b1aee8-bdd0c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu.cu#L93)

<a id="type-400b8187b1aee8-236c6d"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_gelu / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu.cu#L104)

<a id="type-400b8187b1aee8-823ea7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu.cu#L195)

<a id="type-b84a73359f6335"></a> **`sm100_conv2d_dgrad_implicit_gemm_f8_f8_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b84a73359f6335-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f8_f8_f32_tensorop_f32.cu#L92)

<a id="type-08db410f88745a"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_alignx`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-08db410f88745a-08c9e3"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4 / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L85)

<a id="type-20211b385751fc"></a> **`s8_s8_void_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-20211b385751fc-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L70)

<a id="type-20211b385751fc-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L73)

<a id="type-20211b385751fc-9f9528"></a> `SM100Only_Device_Gemm_s8n_s8t_void_s32n_tensor_op_f32 / 64x64x128_4x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L119)

<a id="type-20211b385751fc-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L145)

<a id="type-20211b385751fc-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L148)

<a id="type-20211b385751fc-236c6d"></a> `SM100Only_Device_Gemm_s8t_s8n_void_s32t_tensor_op_f32 / 64x128x128_1x4x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L191)

<a id="type-be513e2357e679"></a> **`sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-be513e2357e679-fbf087"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `tuple<ElementA, TransformA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32.cu#L65)

<a id="type-be513e2357e679-ba1988"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `tuple<ElementB, TransformB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32.cu#L70)

<a id="type-be513e2357e679-236c6d"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16t_f32t_tensorop_1sm / 128x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32.cu#L100)

<a id="type-be513e2357e679-5232d0"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16n_f32n_tensorop_1sm / 512x256x64_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32.cu#L152)

<a id="type-f0dbd6ed0a773d"></a> **`sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_preferred_cluster`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f0dbd6ed0a773d-fbf087"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `tuple<ElementA, TransformA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_preferred_cluster.cu#L66)

<a id="type-f0dbd6ed0a773d-ba1988"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `tuple<ElementB, TransformB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_preferred_cluster.cu#L71)

<a id="type-f0dbd6ed0a773d-236c6d"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16t_f32t_tensorop_1sm_preferred_cluster / 64x128x64_0x0x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_preferred_cluster.cu#L101)

<a id="type-9450c3dec0ab6c"></a> **`sm100_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9450c3dec0ab6c-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32_with_fusion.cu#L85)

<a id="type-d5084bf7b00ea3"></a> **`sm100_gemm_f16_f16_f16_tensor_op_f32_b2b`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d5084bf7b00ea3-d78966"></a> `SM100_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f32_b2b / 128x64x64_1x1x1_128x256x64_1x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop0` 和 epilogue `CollectiveEpilogue0` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f16_tensor_op_f32_b2b.cu#L84)

<a id="type-d5084bf7b00ea3-cc7f7b"></a> `SM100_Device_Gemm_f16t_f16n_f16t_tensor_op_gmma_f32_b2b / 128x64x64_1x1x1_128x256x64_1x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop1` 和 epilogue `CollectiveEpilogue1` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f16_tensor_op_f32_b2b.cu#L113)

<a id="type-454716efc193e2"></a> **`sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-454716efc193e2-f612fa"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `decltype(make_tuple(ElementA{}, ElementSF{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L71)

<a id="type-454716efc193e2-0e3bb3"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `decltype(make_tuple(ElementB{}, ElementSF{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L72)

<a id="type-454716efc193e2-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L76)

<a id="type-454716efc193e2-2f6d57"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L107)

<a id="type-39de160f8fa3fa"></a> **`sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-39de160f8fa3fa-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-b1219803677a53"></a> **`sm100_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b1219803677a53-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-218f527362b54c"></a> **`sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-218f527362b54c-f1c003"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `tuple<ElementA, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L73)

<a id="type-218f527362b54c-654cf6"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `tuple<ElementB, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L74)

<a id="type-218f527362b54c-45dd50"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L80)

<a id="type-218f527362b54c-83024c"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_1sm_f32_ptr_array / 128x128x256_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L101)

<a id="type-218f527362b54c-878db3"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L280)

<a id="type-5ea425f528a2e3"></a> **`sm100_conv3d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5ea425f528a2e3-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-7d7ddeaccba93a"></a> **`s8_s8_s32_s32_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7d7ddeaccba93a-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L70)

<a id="type-7d7ddeaccba93a-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L73)

<a id="type-7d7ddeaccba93a-236c6d"></a> `SM100Only_Device_Gemm_s8t_s8n_s32t_s32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_rowscale_bias_relu`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L127)

<a id="type-491bfe8ec251a8"></a> **`s8_s8_s32_s32_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-491bfe8ec251a8-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L70)

<a id="type-491bfe8ec251a8-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L73)

<a id="type-491bfe8ec251a8-236c6d"></a> `SM100Only_Device_Gemm_s8t_s8n_s32t_s32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_rowscale_bias_relu`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L127)

<a id="type-3ddcf475a393e8"></a> **`sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3ddcf475a393e8-65b78f"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L91)

<a id="type-3ddcf475a393e8-83024c"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_ptr_array / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L102)

<a id="type-3ddcf475a393e8-16f5f2"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L185)

<a id="type-efe5f53508e5bf"></a> **`sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-efe5f53508e5bf-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L85)

<a id="type-efe5f53508e5bf-83024c"></a> `SM100_Device_Gemm_f32t_f32n_f32n_tensor_op_1sm_f32_ptr_array / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L109)

<a id="type-efe5f53508e5bf-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f32_f32_f32_tensor_op_f32_ptr_array.cu#L259)

<a id="type-df9fcddcd21021"></a> **`nvf4_nvf4_bf16_bf16_features`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-df9fcddcd21021-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L80)

<a id="type-df9fcddcd21021-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L83)

<a id="type-df9fcddcd21021-236c6d"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 128x128x256_4x2x1_1sm_auto_runtime_dtypes`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L126)

<a id="type-df9fcddcd21021-9f9528"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 128x128x256_1x4x1_1sm_auto_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L277)

<a id="type-4cd0e0f275e20f"></a> **`sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4cd0e0f275e20f-68e831"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L92)

<a id="type-a12eb421dbd4fa"></a> **`sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a12eb421dbd4fa-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L73)

<a id="type-a12eb421dbd4fa-236c6d"></a> `SM100_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L104)

<a id="type-63a98794c4e1ad"></a> **`sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-63a98794c4e1ad-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-0b1ad99a20655f"></a> **`f6f4_f6f4_void_f32_nn_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0b1ad99a20655f-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L100)

<a id="type-0b1ad99a20655f-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L103)

<a id="type-0b1ad99a20655f-9f9528"></a> `SM100Only_Device_Gemm_e2m1n_e2m3n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L149)

<a id="type-0b1ad99a20655f-236c6d"></a> `SM100Only_Device_Gemm_e3m2n_e2m1n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L221)

<a id="type-f44371ceb37367"></a> **`sm100_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f44371ceb37367-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv1d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-9d782f36c3bb1e"></a> **`f6f4_f6f4_void_f32_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9d782f36c3bb1e-0fdd60"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L100)

<a id="type-9d782f36c3bb1e-0f5d0d"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L103)

<a id="type-9d782f36c3bb1e-236c6d"></a> `SM100Only_Device_Gemm_e2m1n_e2m3t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L146)

<a id="type-9d782f36c3bb1e-9f9528"></a> `SM100Only_Device_Gemm_e2m1n_e2m1t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm_streamK`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L220)

<a id="type-6b6624821c96d5"></a> **`sm100_conv2d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6b6624821c96d5-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-57227fa7852ce5"></a> **`sm100_conv2d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-57227fa7852ce5-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm100_conv2d_dgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-b966cace10afa0"></a> **`sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b966cace10afa0-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu#L92)

<a id="type-4187d61b0e5a39"></a> **`sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4187d61b0e5a39-68e831"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L92)

<a id="type-e7a2c864f164c2"></a> **`mxf8_mxf6_f16_f8_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e7a2c864f164c2-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf6_f16_f8_nt_layout.cu#L96)

<a id="type-e7a2c864f164c2-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf6_f16_f8_nt_layout.cu#L99)

<a id="type-e7a2c864f164c2-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe4m3n_ue8m0xe2m3t_f16_f8t_bstensorop_f32 / 128x128x128_1x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf8_mxf6_f16_f8_nt_layout.cu#L142)

<a id="type-f6b53a525ab5da"></a> **`sm100_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f6b53a525ab5da-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm100_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L92)

<a id="type-a0753797aad188"></a> **`sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a0753797aad188-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L92)

<a id="type-b455a5cbc2992d"></a> **`sm100_conv3d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b455a5cbc2992d-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm100_conv3d_dgrad_implicit_gemm_f8_f8_f8_tensorop_f32.cu#L92)

<a id="type-eea7a581910b87"></a> **`f16_f16_f16_f16_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-eea7a581910b87-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L76)

<a id="type-eea7a581910b87-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L79)

<a id="type-eea7a581910b87-236c6d"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_relu`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L134)

<a id="type-eea7a581910b87-fed41f"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `uint1b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L270)

<a id="type-eea7a581910b87-d695a0"></a> 全局内存映射 `GmemLayoutAux` 在此特化采用 `GmemLayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L271)

<a id="type-eea7a581910b87-924ed2"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L358)

<a id="type-ca8eb1f9f6848b"></a> **`sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ca8eb1f9f6848b-fbf087"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `tuple<ElementA, TransformA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L69)

<a id="type-ca8eb1f9f6848b-ba1988"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `tuple<ElementB, TransformB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L74)

<a id="type-ca8eb1f9f6848b-0dbc3c"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmPlanarComplexSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L83)

<a id="type-ca8eb1f9f6848b-83024c"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16t_f32n_tensorop_ptr_array_1sm / 128x64x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L107)

<a id="type-ca8eb1f9f6848b-0259a7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmPlanarComplexSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L193)

<a id="type-21d71ffc66f89c"></a> **`sm100_conv1d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-21d71ffc66f89c-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm100_conv1d_fprop_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L92)

<a id="type-628cb366f4a4ed"></a> **`sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-628cb366f4a4ed-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv1d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_with_fusion.cu#L85)

<a id="type-229ab21dc23d37"></a> **`sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-229ab21dc23d37-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L73)

<a id="type-229ab21dc23d37-236c6d"></a> `SM100_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L104)

<a id="type-c659b2797d69ca"></a> **`sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c659b2797d69ca-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L85)

<a id="type-c659b2797d69ca-2f6d57"></a> `SM100_Device_Gemm_f16t_f16n_f16n_tensor_op_1sm_f32_group / 128x128x64_1x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L109)

<a id="type-c659b2797d69ca-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f32_group_gemm.cu#L201)

<a id="type-351e2ec45b92aa"></a> **`mxf6_mxf6_void_bf16_nt_layout`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-351e2ec45b92aa-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_nt_layout.cu#L96)

<a id="type-351e2ec45b92aa-1352f6"></a> 全局内存映射 `GmemLayoutD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_nt_layout.cu#L99)

<a id="type-351e2ec45b92aa-236c6d"></a> `SM100Only_Device_Gemm_ue8m0xe2m3n_ue8m0xe2m3t_void_bf16t_bstensorop_f32 / 128x128x128_4x4x1_1sm_auto`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/mxf6_mxf6_void_bf16_nt_layout.cu#L142)

<a id="type-b394d12fde8786"></a> **`sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b394d12fde8786-f1c003"></a> 矩阵乘加路径 `MmaTypePairA` 在此特化采用 `tuple<ElementA, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L73)

<a id="type-b394d12fde8786-654cf6"></a> 矩阵乘加路径 `MmaTypePairB` 在此特化采用 `tuple<ElementB, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L74)

<a id="type-b394d12fde8786-45dd50"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L80)

<a id="type-b394d12fde8786-83024c"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_1sm_f32_ptr_array / 128x128x256_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L101)

<a id="type-b394d12fde8786-878db3"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L280)

<a id="type-c7696c73dcc967"></a> **`sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c7696c73dcc967-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L85)

<a id="type-c7696c73dcc967-83024c"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_1sm_f16_ptr_array / 64x128x64_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L109)

<a id="type-c7696c73dcc967-4d197f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L259)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
