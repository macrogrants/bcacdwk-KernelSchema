# SM120 gemm · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-6edee936e41a4f"></a> **`sm120_gemm_f4_f4_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6edee936e41a4f-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L76)

<a id="type-6edee936e41a4f-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_void_f32_tensor_op / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L99)

<a id="type-e5e35e03c2a201"></a> **`sm120_gemm_f4_f4_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-e5e35e03c2a201-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L76)

<a id="type-e5e35e03c2a201-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L99)

<a id="type-3d33207fdde29c"></a> **`sm120_gemm_f6_f6_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-3d33207fdde29c-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L76)

<a id="type-3d33207fdde29c-236c6d"></a> `SM120_Device_Gemm_fe3m2t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L99)

<a id="type-aa2ec15b34fe1a"></a> **`sm120_gemm_f6_f6_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-aa2ec15b34fe1a-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L76)

<a id="type-aa2ec15b34fe1a-236c6d"></a> `SM120_Device_Gemm_fe3m2t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L99)

<a id="type-c2cf31644f04a9"></a> **`sm120_gemm_f4_f8_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-c2cf31644f04a9-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L76)

<a id="type-c2cf31644f04a9-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe5m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L99)

<a id="type-6af55d29b452f0"></a> **`sm120_gemm_f4_f8_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6af55d29b452f0-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L76)

<a id="type-6af55d29b452f0-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe5m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L99)

<a id="type-a18aa640031e67"></a> **`sm120_gemm_f4_f8_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-a18aa640031e67-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L76)

<a id="type-a18aa640031e67-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe5m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L99)

<a id="type-79db0e3983972f"></a> **`sm120_gemm_f4_f6_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-79db0e3983972f-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L76)

<a id="type-79db0e3983972f-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L99)

<a id="type-ab657ab4f4a839"></a> **`sm120_gemm_f4_f4_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-ab657ab4f4a839-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L76)

<a id="type-ab657ab4f4a839-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_void_f32_tensor_op / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L99)

<a id="type-ee4815e2c29360"></a> **`sm120_gemm_f6_f8_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-ee4815e2c29360-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L76)

<a id="type-ee4815e2c29360-236c6d"></a> `SM120_Device_Gemm_fe3m2t_fe4m3n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L99)

<a id="type-4d121b93e97e54"></a> **`sm120_gemm_f6_f6_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-4d121b93e97e54-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L76)

<a id="type-4d121b93e97e54-236c6d"></a> `SM120_Device_Gemm_fe3m2t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L99)

<a id="type-2ba5dd0423d520"></a> **`sm120_gemm_f4_f6_f16_tensor_op_narrow_output`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-2ba5dd0423d520-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L78)

<a id="type-2ba5dd0423d520-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_fe2m3n / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L101)

<a id="type-50a0c1e9c4e5fa"></a> **`sm120_gemm_f4_f6_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-50a0c1e9c4e5fa-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L76)

<a id="type-50a0c1e9c4e5fa-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L99)

<a id="type-d06e9c8e3d9f47"></a> **`sm120_gemm_f4_f6_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d06e9c8e3d9f47-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L76)

<a id="type-d06e9c8e3d9f47-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L99)

<a id="type-5fbb3d2c3f16d0"></a> **`sm120_gemm_f8_f8_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-5fbb3d2c3f16d0-dca46d"></a> `TileShape` 的形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op.cu#L75)

<a id="type-5fbb3d2c3f16d0-236c6d"></a> `SM120_Device_Gemm_fe4m3t_fe4m3n_f32n_tensor_op_f32 / 128x64x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op.cu#L98)

<a id="type-5fbc8fe28dc166"></a> **`sm120_gemm_f4_f6_f32_tensor_op_narrow_output`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-5fbc8fe28dc166-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L78)

<a id="type-5fbc8fe28dc166-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_fe2m3n / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L101)

<a id="type-a2d941faaec31b"></a> **`sm120_gemm_f6_f6_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-a2d941faaec31b-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L76)

<a id="type-a2d941faaec31b-236c6d"></a> `SM120_Device_Gemm_fe3m2t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L99)

<a id="type-86c1bf875708f9"></a> **`sm120_gemm_f8_f8_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-86c1bf875708f9-dca46d"></a> `TileShape` 的形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L75)

<a id="type-86c1bf875708f9-236c6d"></a> `SM120_Device_Gemm_fe4m3t_fe4m3n_f16n_tensor_op_f32 / 128x64x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L98)

<a id="type-51900b4b989ad0"></a> **`sm120_gemm_f4_f6_f16_tensor_op_narrow_output`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-51900b4b989ad0-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L78)

<a id="type-51900b4b989ad0-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_fe2m3n / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L101)

<a id="type-282e81fc989245"></a> **`sm120_gemm_f8_f8_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-282e81fc989245-dca46d"></a> `TileShape` 的形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L75)

<a id="type-282e81fc989245-236c6d"></a> `SM120_Device_Gemm_fe4m3t_fe4m3n_f16n_tensor_op_f32 / 128x64x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L98)

<a id="type-f4461ba4b1c000"></a> **`sm120_gemm_f4_f6_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-f4461ba4b1c000-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L76)

<a id="type-f4461ba4b1c000-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L99)

<a id="type-b295a9c34a1580"></a> **`sm120_gemm_f8_f8_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-b295a9c34a1580-dca46d"></a> `TileShape` 的形状在该实例绑定为 128×64×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op.cu#L75)

<a id="type-b295a9c34a1580-236c6d"></a> `SM120_Device_Gemm_fe4m3t_fe4m3n_f32n_tensor_op_f32 / 128x64x64_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op.cu#L98)

<a id="type-33c3eaa3a90340"></a> **`sm120_gemm_f6_f8_f16_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-33c3eaa3a90340-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L76)

<a id="type-33c3eaa3a90340-236c6d"></a> `SM120_Device_Gemm_fe3m2t_fe4m3n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L99)

<a id="type-9cc9a369242e0d"></a> **`sm120_gemm_f4_f4_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-9cc9a369242e0d-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L76)

<a id="type-9cc9a369242e0d-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L99)

<a id="type-2faab0978129f7"></a> **`sm120_gemm_f6_f8_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-2faab0978129f7-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L76)

<a id="type-2faab0978129f7-236c6d"></a> `SM120_Device_Gemm_fe3m2t_fe4m3n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L99)

<a id="type-f921ece556bb95"></a> **`sm120_gemm_f4_f6_f32_tensor_op_narrow_output`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-f921ece556bb95-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L78)

<a id="type-f921ece556bb95-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_fe2m3n / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L101)

<a id="type-a2fc9ec5692fd5"></a> **`sm120_gemm_f6_f8_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-a2fc9ec5692fd5-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L76)

<a id="type-a2fc9ec5692fd5-236c6d"></a> `SM120_Device_Gemm_fe3m2t_fe4m3n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L99)

<a id="type-6ff32626c0b05f"></a> **`sm120_gemm_f4_f8_f32_tensor_op`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-6ff32626c0b05f-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L76)

<a id="type-6ff32626c0b05f-236c6d"></a> `SM120_Device_Gemm_fe2m1t_fe5m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L99)

<a id="type-653b4056325401"></a> **`sm120_gemm_f8_f8_f32_tensor_op_group_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED)`。

<a id="type-653b4056325401-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L81)

<a id="type-653b4056325401-98c0be"></a> `SM120_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_f32_group_pingpong / 128x128x128_1x1x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int, int, int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L105)

<a id="type-653b4056325401-3a1002"></a> `TileShape_MNK` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L129)

<a id="type-a623e09d2eea06"></a> **`::CutlassFP8GroupwiseScaledGroupGEMMSM120`**。条件 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM120_CUH_，编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-a623e09d2eea06-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L138)

<a id="type-a623e09d2eea06-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L139)

<a id="type-a623e09d2eea06-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L158)

<a id="type-6fbd14a1ab1514"></a> **`::CutlassGroupwiseScaledGEMMSM120`**。条件 `编译分支 FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_，编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-6fbd14a1ab1514-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L87)

<a id="type-6fbd14a1ab1514-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L88)

<a id="type-6fbd14a1ab1514-d7f086"></a> GEMM kernel 在此以问题形状 `Shape<int, int, int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L106)

<a id="type-96d7eea430c76d"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED)`。

<a id="type-96d7eea430c76d-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L64)

<a id="type-96d7eea430c76d-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L72)

<a id="type-96d7eea430c76d-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L76)

<a id="type-96d7eea430c76d-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L78)

<a id="type-96d7eea430c76d-2f6d57"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / row_sf`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L124)

<a id="type-96d7eea430c76d-29aaba"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L152)

<a id="type-ff36c970b67d3c"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED)`。

<a id="type-ff36c970b67d3c-df4dcf"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L64)

<a id="type-ff36c970b67d3c-621c1f"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L65)

<a id="type-ff36c970b67d3c-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L73)

<a id="type-ff36c970b67d3c-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L77)

<a id="type-ff36c970b67d3c-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L79)

<a id="type-ff36c970b67d3c-2f6d57"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_pingpong / row_sf`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L125)

<a id="type-98a6c7220aebd5"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED)`。

<a id="type-98a6c7220aebd5-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L64)

<a id="type-98a6c7220aebd5-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L72)

<a id="type-98a6c7220aebd5-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L76)

<a id="type-98a6c7220aebd5-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L78)

<a id="type-98a6c7220aebd5-2f6d57"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / row_sf`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L124)

<a id="type-98a6c7220aebd5-a95dbf"></a> `TileShape_MNK` 的形状在该实例绑定为 128×32×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L150)

<a id="type-98a6c7220aebd5-29aaba"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L223)

<a id="type-5ce125614116bd"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED)`。

<a id="type-5ce125614116bd-df4dcf"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L64)

<a id="type-5ce125614116bd-621c1f"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L65)

<a id="type-5ce125614116bd-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L73)

<a id="type-5ce125614116bd-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L77)

<a id="type-5ce125614116bd-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L79)

<a id="type-5ce125614116bd-2f6d57"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_pingpong / row_sf`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L125)

<a id="type-404ca34fff28d6"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED)`。

<a id="type-404ca34fff28d6-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L64)

<a id="type-404ca34fff28d6-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L72)

<a id="type-404ca34fff28d6-e9f862"></a> 全局内存映射 `GmemLayoutC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L76)

<a id="type-404ca34fff28d6-c6d3d6"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L78)

<a id="type-404ca34fff28d6-2f6d57"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / row_sf`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L124)

<a id="type-404ca34fff28d6-29aaba"></a> `TileShape_MNK` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L152)

<a id="type-8b74cdeb289853"></a> **`::gemm_interleaved`**。

<a id="type-8b74cdeb289853-129bf5"></a> 矩阵原子类型 `MMAOp` 随 `TiledMma` 的关联类型 `MMA_Atom_Arch` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/gemm_with_interleave.h#L68)

<a id="type-68d6fe905c1879"></a> **`DeviceGemmMxfp8GemmSm120_`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-68d6fe905c1879-ed9aed"></a> 元素或操作数表示 `OutElementType` 在此特化采用 `flashinfer::cutlass_dtype<T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L79)

<a id="type-68d6fe905c1879-f742b7"></a> `CTAShape` 的形状在该实例绑定为 `Shape<Int<CTA_M_>, Int<CTA_N_>, Int<CTA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L80)

<a id="type-68d6fe905c1879-1e26d5"></a> 元素或操作数表示 `ElementType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L83)

<a id="type-68d6fe905c1879-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L103)

<a id="type-68d6fe905c1879-90619e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::collective::KernelScheduleAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L106)

<a id="type-1e2baefddb4123"></a> **`GemmUniversal`**。

<a id="type-1e2baefddb4123-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L94)

<a id="type-1e2baefddb4123-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L95)

<a id="type-1e2baefddb4123-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L103)

<a id="type-1e2baefddb4123-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L104)

<a id="type-1e2baefddb4123-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L110)

<a id="type-1e2baefddb4123-b8988a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, TileShape, ClusterShape ,TileSchedulerPipelineStageCount >::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L111)

<a id="type-1e2baefddb4123-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L116)

<a id="type-1e2baefddb4123-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L117)

<a id="type-1e2baefddb4123-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L148)

<a id="type-1e2baefddb4123-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L150)

<a id="type-1e2baefddb4123-be0d2a"></a> 生产消费流水结构 `TileSchedulerPipelineState` 随 `TileSchedulerPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L151)

<a id="type-1e2baefddb4123-6c5c08"></a> 生产消费流水结构 `TileSchedulerThrottlePipeline` 随 `TileScheduler` 的关联类型 `ThrottlePipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L152)

<a id="type-1e2baefddb4123-b49984"></a> 生产消费流水结构 `TileSchedulerThrottlePipelineState` 随 `TileSchedulerThrottlePipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L153)

<a id="type-1e2baefddb4123-8715bc"></a> 任务分发或静态调度 `TileSchedulerStorage` 随 `TileScheduler` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L154)

<a id="type-c5ba4cee5e9a7f"></a> **`GemmUniversal`**。

<a id="type-c5ba4cee5e9a7f-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L94)

<a id="type-c5ba4cee5e9a7f-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L95)

<a id="type-c5ba4cee5e9a7f-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L103)

<a id="type-c5ba4cee5e9a7f-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L104)

<a id="type-c5ba4cee5e9a7f-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L110)

<a id="type-c5ba4cee5e9a7f-b8988a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, TileShape, ClusterShape ,TileSchedulerPipelineStageCount >::Scheduler`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L111)

<a id="type-c5ba4cee5e9a7f-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L116)

<a id="type-c5ba4cee5e9a7f-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L117)

<a id="type-c5ba4cee5e9a7f-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L148)

<a id="type-c5ba4cee5e9a7f-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L150)

<a id="type-c5ba4cee5e9a7f-be0d2a"></a> 生产消费流水结构 `TileSchedulerPipelineState` 随 `TileSchedulerPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L151)

<a id="type-c5ba4cee5e9a7f-6c5c08"></a> 生产消费流水结构 `TileSchedulerThrottlePipeline` 随 `TileScheduler` 的关联类型 `ThrottlePipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L152)

<a id="type-c5ba4cee5e9a7f-b49984"></a> 生产消费流水结构 `TileSchedulerThrottlePipelineState` 随 `TileSchedulerThrottlePipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L153)

<a id="type-c5ba4cee5e9a7f-8715bc"></a> 任务分发或静态调度 `TileSchedulerStorage` 随 `TileScheduler` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L154)

<a id="type-16fe10b2ba2aa4"></a> **`GemmUniversal`**。

<a id="type-16fe10b2ba2aa4-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L94)

<a id="type-16fe10b2ba2aa4-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L95)

<a id="type-16fe10b2ba2aa4-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L103)

<a id="type-16fe10b2ba2aa4-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L104)

<a id="type-16fe10b2ba2aa4-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L110)

<a id="type-16fe10b2ba2aa4-b8988a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, TileShape, ClusterShape ,TileSchedulerPipelineStageCount >::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L111)

<a id="type-16fe10b2ba2aa4-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L116)

<a id="type-16fe10b2ba2aa4-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L117)

<a id="type-16fe10b2ba2aa4-5822f3"></a> 同步对象 `LoadWarpOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L148)

<a id="type-16fe10b2ba2aa4-b6c1e9"></a> 生产消费流水结构 `TileSchedulerPipeline` 随 `TileScheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L150)

<a id="type-16fe10b2ba2aa4-be0d2a"></a> 生产消费流水结构 `TileSchedulerPipelineState` 随 `TileSchedulerPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L151)

<a id="type-16fe10b2ba2aa4-6c5c08"></a> 生产消费流水结构 `TileSchedulerThrottlePipeline` 随 `TileScheduler` 的关联类型 `ThrottlePipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L152)

<a id="type-16fe10b2ba2aa4-b49984"></a> 生产消费流水结构 `TileSchedulerThrottlePipelineState` 随 `TileSchedulerThrottlePipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L153)

<a id="type-16fe10b2ba2aa4-8715bc"></a> 任务分发或静态调度 `TileSchedulerStorage` 随 `TileScheduler` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L154)

<a id="type-93c8cdbafbf922"></a> **`MMA_Traits<SM120::BLOCKSCALED::SM120_16x8x32_TN_VS<a_type, b_type, c_type, sf_type, VS>>`**。

<a id="type-93c8cdbafbf922-9dbc09"></a> 坐标到存储偏移的映射 `SFALayout` 在此特化采用 `Layout<Shape <Shape <_2,_2,_8>,_32>,`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L194)

<a id="type-93c8cdbafbf922-58c791"></a> 坐标到存储偏移的映射 `SFBLayout` 在此特化采用 `Layout<Shape <Shape <_4,_8>,_32>,`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L197)

<a id="type-e027245d6ef6de"></a> **`MMA_Traits<SM120::BLOCKSCALED::SM120_16x8x64_TN_VS<a_type, b_type, c_type, sf_type, VS>>`**。

<a id="type-e027245d6ef6de-38d521"></a> 坐标到存储偏移的映射 `SFALayout` 在此特化采用 `Layout<Shape <Shape <_2,_2,_8>,_64>,`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L158)

<a id="type-e027245d6ef6de-8a5ad2"></a> 坐标到存储偏移的映射 `SFBLayout` 在此特化采用 `Layout<Shape <Shape <_4,_8>,_64>,`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L161)

<a id="type-c7f153684af189"></a> **`MMA_Traits<SM120::BLOCKSCALED::SPARSE::SM120_SPARSE_16x8x128_TN_VS<a_type, b_type, c_type, sf_type, VS>>`**。

<a id="type-c7f153684af189-ea7690"></a> `SFALayout` 的坐标映射在该实例绑定为 `Layout<Shape <Shape <_2,_2,_8>,_128>, Stride<Stride<_8,_0,_1>, _16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L259)

<a id="type-c7f153684af189-57040d"></a> `SFBLayout` 的坐标映射在该实例绑定为 `Layout<Shape <Shape <_4,_8>,_128>, Stride<Stride<_0,_1>, _8>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L262)

<a id="type-584f0b4944b14e"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-584f0b4944b14e-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1789)

<a id="type-584f0b4944b14e-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1790)

<a id="type-f7231236b85141"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-f7231236b85141-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1895)

<a id="type-f7231236b85141-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1896)

<a id="type-c3dfbf404df118"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-c3dfbf404df118-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1842)

<a id="type-c3dfbf404df118-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1843)

<a id="type-1e62d97ebbab4a"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-1e62d97ebbab4a-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1948)

<a id="type-1e62d97ebbab4a-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1949)

<a id="type-b6a202703bb699"></a> **`SM120_16x8x32_TN_VS<float_e2m1_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-b6a202703bb699-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2001)

<a id="type-b6a202703bb699-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2002)

<a id="type-bf822fca778aea"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-bf822fca778aea-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2319)

<a id="type-bf822fca778aea-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2320)

<a id="type-3e2d7b314b851c"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-3e2d7b314b851c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2425)

<a id="type-3e2d7b314b851c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2426)

<a id="type-2525d7407b503e"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-2525d7407b503e-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2372)

<a id="type-2525d7407b503e-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2373)

<a id="type-838871d622d4dc"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-838871d622d4dc-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2478)

<a id="type-838871d622d4dc-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2479)

<a id="type-469d5c9d6bc43d"></a> **`SM120_16x8x32_TN_VS<float_e2m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-469d5c9d6bc43d-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2531)

<a id="type-469d5c9d6bc43d-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2532)

<a id="type-665a0040aedcf9"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-665a0040aedcf9-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2054)

<a id="type-665a0040aedcf9-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2055)

<a id="type-7da738c7c28a8a"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-7da738c7c28a8a-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2160)

<a id="type-7da738c7c28a8a-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2161)

<a id="type-d5f8f6049db803"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-d5f8f6049db803-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2107)

<a id="type-d5f8f6049db803-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2108)

<a id="type-39838e93223069"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-39838e93223069-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2213)

<a id="type-39838e93223069-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2214)

<a id="type-f8f0dfbeea68a3"></a> **`SM120_16x8x32_TN_VS<float_e3m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-f8f0dfbeea68a3-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2266)

<a id="type-f8f0dfbeea68a3-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2267)

<a id="type-53f9abec1f38aa"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-53f9abec1f38aa-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2584)

<a id="type-53f9abec1f38aa-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2585)

<a id="type-7929e317769b4f"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-7929e317769b4f-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2690)

<a id="type-7929e317769b4f-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2691)

<a id="type-a65e152c377b6d"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-a65e152c377b6d-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2637)

<a id="type-a65e152c377b6d-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2638)

<a id="type-612246b5665514"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-612246b5665514-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2743)

<a id="type-612246b5665514-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2744)

<a id="type-a65db716c9ed8f"></a> **`SM120_16x8x32_TN_VS<float_e4m3_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-a65db716c9ed8f-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2796)

<a id="type-a65db716c9ed8f-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2797)

<a id="type-1041bdd7624cbd"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-1041bdd7624cbd-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2849)

<a id="type-1041bdd7624cbd-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2850)

<a id="type-d167ada19f3a6c"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-d167ada19f3a6c-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2955)

<a id="type-d167ada19f3a6c-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2956)

<a id="type-7e96e4b5962a83"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e3m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-7e96e4b5962a83-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2902)

<a id="type-7e96e4b5962a83-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L2903)

<a id="type-2506dd4c1d34bd"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e4m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-2506dd4c1d34bd-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3008)

<a id="type-2506dd4c1d34bd-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3009)

<a id="type-2b7702c1b47433"></a> **`SM120_16x8x32_TN_VS<float_e5m2_t, float_e5m2_t, float, float_ue8m0_t, VS>`**。

<a id="type-2b7702c1b47433-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3061)

<a id="type-2b7702c1b47433-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3062)

<a id="type-22dbad0be2a6d8"></a> **`SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>`**。

<a id="type-22dbad0be2a6d8-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3173)

<a id="type-22dbad0be2a6d8-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3174)

<a id="type-b462eb409a8ede"></a> **`SM120_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-b462eb409a8ede-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3117)

<a id="type-b462eb409a8ede-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L3118)

<a id="type-2b89e2e24a6454"></a> **`SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue4m3_t, VS>`**。

<a id="type-2b89e2e24a6454-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3364)

<a id="type-2b89e2e24a6454-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3365)

<a id="type-c4034738ccb080"></a> **`SM120_SPARSE_16x8x128_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-c4034738ccb080-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3310)

<a id="type-c4034738ccb080-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L3311)

<a id="type-6c3bc2f27c05f4"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e2m1_t, float, float_ue8m0_t, VS>`**。

<a id="type-6c3bc2f27c05f4-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L1982)

<a id="type-6c3bc2f27c05f4-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L1983)

<a id="type-7207b21d6af580"></a> **`SM120_SPARSE_16x8x64_TN_VS<float_e2m1_t, float_e2m3_t, float, float_ue8m0_t, VS>`**。

<a id="type-7207b21d6af580-e639bf"></a> `SFARegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2088)

<a id="type-7207b21d6af580-c358e2"></a> `SFBRegisters` 需要 1 份 `uint8_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L2089)

[返回SM120 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
