# SM103 gemm · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-9df1a75ae8c9d3"></a> **`90_sm103_fp4_ultra_grouped_gemm`**。

<a id="type-9df1a75ae8c9d3-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L103)

<a id="type-d4f03a4e45edf2"></a> **`90_sm103_fp4_ultra_grouped_gemm`**。

<a id="type-d4f03a4e45edf2-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L103)

<a id="type-3d70f3c472568b"></a> **`90_sm103_fp4_ultra_grouped_gemm`**。

<a id="type-3d70f3c472568b-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L103)

<a id="type-ee021c25aa92c1"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-ee021c25aa92c1-83024c"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_array / 512x512x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L87)

<a id="type-6a769425c62803"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-6a769425c62803-83024c"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_ptr_array / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L87)

<a id="type-2bd3a9aaa98d72"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-2bd3a9aaa98d72-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32 / 256x256x768_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L84)

<a id="type-42ef7b8512c51a"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-42ef7b8512c51a-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32 / 512x512x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L84)

<a id="type-7b36acd30316b8"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-7b36acd30316b8-5232d0"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_streamk / 256x256x768_2x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L84)

<a id="type-02fcda8bb7b8b3"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-02fcda8bb7b8b3-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32 / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L85)

<a id="type-23fbb2c9e909a4"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-23fbb2c9e909a4-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32 / 512x256x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L85)

<a id="type-b34378b65b5f5f"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-b34378b65b5f5f-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32 / 256x256x768_2x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm.cu#L84)

<a id="type-cbf28e4d87f252"></a> **`90_sm103_fp4_ultra_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-cbf28e4d87f252-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L130)

<a id="type-cbf28e4d87f252-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L144)

<a id="type-1bdb008357dc3a"></a> **`90_sm103_fp4_ultra_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-1bdb008357dc3a-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L130)

<a id="type-1bdb008357dc3a-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L144)

<a id="type-2a0682630484d7"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-2a0682630484d7-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32 / 512x512x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x256.cu#L84)

<a id="type-38090cea96cf4e"></a> **`89_sm103_fp4_ultra_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-38090cea96cf4e-8a6439"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L85)

<a id="type-38090cea96cf4e-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L86)

<a id="type-38090cea96cf4e-1173ef"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L91)

<a id="type-38090cea96cf4e-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L92)

<a id="type-38090cea96cf4e-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L98)

<a id="type-38090cea96cf4e-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L99)

<a id="type-38090cea96cf4e-b8cdeb"></a> `MmaTileShape1Sm` 的形状在该实例绑定为 `Shape<_128, _256, Int<768>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L110)

<a id="type-38090cea96cf4e-236a2c"></a> `MmaTileShape2Sm` 的形状在该实例绑定为 `Shape<_256, _256, Int<768>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L111)

<a id="type-38090cea96cf4e-197b7a"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop1Sm` 和 epilogue `CollectiveEpilogue1Sm` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L153)

<a id="type-38090cea96cf4e-6af132"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop2Sm` 和 epilogue `CollectiveEpilogue2Sm` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L160)

<a id="type-fc82a37f173a1c"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-fc82a37f173a1c-83024c"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_array / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L87)

<a id="type-a3efc562468623"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-a3efc562468623-5232d0"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_streamk / 256x256x768_2x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_stream_k.cu#L84)

<a id="type-a0cf2109c1a539"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-a0cf2109c1a539-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32 / 512x256x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x128.cu#L85)

<a id="type-b8db5e2cb34c3b"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-b8db5e2cb34c3b-83024c"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_array / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L87)

<a id="type-77acc011ad447c"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-77acc011ad447c-2f6d57"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_group / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L87)

<a id="type-ba2b5ab6ad6864"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-ba2b5ab6ad6864-2f6d57"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_group / 512x512x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L87)

<a id="type-9ea5aefae24c97"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-9ea5aefae24c97-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32 / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L85)

<a id="type-ae57b766d0d90b"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-ae57b766d0d90b-83024c"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_array / 512x512x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L87)

<a id="type-68922c3bc30bab"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-68922c3bc30bab-83024c"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_ptr_array / 512x256x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L87)

<a id="type-e3a964422e45b0"></a> **`89_sm103_fp4_ultra_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-e3a964422e45b0-8a6439"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L85)

<a id="type-e3a964422e45b0-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L86)

<a id="type-e3a964422e45b0-1173ef"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L91)

<a id="type-e3a964422e45b0-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L92)

<a id="type-e3a964422e45b0-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L98)

<a id="type-e3a964422e45b0-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L99)

<a id="type-e3a964422e45b0-b8cdeb"></a> `MmaTileShape1Sm` 的形状在该实例绑定为 `Shape<_128, _256, Int<768>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L110)

<a id="type-e3a964422e45b0-236a2c"></a> `MmaTileShape2Sm` 的形状在该实例绑定为 `Shape<_256, _256, Int<768>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L111)

<a id="type-e3a964422e45b0-197b7a"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop1Sm` 和 epilogue `CollectiveEpilogue1Sm` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L153)

<a id="type-e3a964422e45b0-6af132"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop2Sm` 和 epilogue `CollectiveEpilogue2Sm` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L160)

<a id="type-92408324c5f898"></a> **`90_sm103_fp4_ultra_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-92408324c5f898-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L130)

<a id="type-92408324c5f898-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L144)

<a id="type-699f2c6e4a2c18"></a> **`89_sm103_fp4_ultra_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-699f2c6e4a2c18-8a6439"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L85)

<a id="type-699f2c6e4a2c18-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L86)

<a id="type-699f2c6e4a2c18-1173ef"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L91)

<a id="type-699f2c6e4a2c18-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L92)

<a id="type-699f2c6e4a2c18-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L98)

<a id="type-699f2c6e4a2c18-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L99)

<a id="type-699f2c6e4a2c18-b8cdeb"></a> `MmaTileShape1Sm` 的形状在该实例绑定为 `Shape<_128, _256, Int<768>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L110)

<a id="type-699f2c6e4a2c18-236a2c"></a> `MmaTileShape2Sm` 的形状在该实例绑定为 `Shape<_256, _256, Int<768>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L111)

<a id="type-699f2c6e4a2c18-197b7a"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop1Sm` 和 epilogue `CollectiveEpilogue1Sm` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L153)

<a id="type-699f2c6e4a2c18-6af132"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop2Sm` 和 epilogue `CollectiveEpilogue2Sm` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L160)

<a id="type-32944ccf5bef70"></a> **`sm103_gemm_f4_tensor_op_f32_nosmem`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-32944ccf5bef70-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_nosmem / 256x128x768_2x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L84)

<a id="type-990ea96f497638"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-990ea96f497638-2f6d57"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_group / 512x512x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L87)

<a id="type-ea8a5c8f374804"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-ea8a5c8f374804-2f6d57"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group / 512x256x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L87)

<a id="type-82bd0096f8c04c"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-82bd0096f8c04c-2f6d57"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_group / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L87)

<a id="type-b9858e6977ad32"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-b9858e6977ad32-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32 / 256x256x768_2x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L84)

<a id="type-e9a28589aad01f"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-e9a28589aad01f-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32 / 512x256x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L84)

<a id="type-e794f0e7119e3e"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-e794f0e7119e3e-2f6d57"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_group / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L87)

<a id="type-68c2a01161683d"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-68c2a01161683d-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32 / 512x512x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L84)

<a id="type-468b2741ea5b4d"></a> **`sm103_gemm_f4_tensor_op_f32_nosmem`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-468b2741ea5b4d-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_nosmem / 256x128x768_2x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_tensor_op_f32_nosmem.cu#L84)

<a id="type-ff2f1ee7e9ea14"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-ff2f1ee7e9ea14-2f6d57"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_group / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L87)

<a id="type-8a0c4b2577a88f"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-8a0c4b2577a88f-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32 / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x192.cu#L85)

<a id="type-f8df85fcf3099a"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-f8df85fcf3099a-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32 / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x192.cu#L85)

<a id="type-dccf0e8bbe909e"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_2sm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-dccf0e8bbe909e-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32 / 256x256x768_2x1x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm.cu#L84)

<a id="type-65836b2a00cd51"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-65836b2a00cd51-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32 / 512x512x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_2sm_256x256.cu#L84)

<a id="type-fb320cb5f25b5c"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-fb320cb5f25b5c-83024c"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_ptr_array / 512x256x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L87)

<a id="type-027164657452c8"></a> **`89_sm103_fp4_ultra_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-027164657452c8-8a6439"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L85)

<a id="type-027164657452c8-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L86)

<a id="type-027164657452c8-1173ef"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L91)

<a id="type-027164657452c8-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L92)

<a id="type-027164657452c8-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L98)

<a id="type-027164657452c8-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L99)

<a id="type-027164657452c8-a14526"></a> 回写路径 `EpilogueFusionOp` 在此特化采用 `epilogue::fusion::LinearCombination<ElementD, ElementAccumulator, ElementC, ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L114)

<a id="type-027164657452c8-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L137)

<a id="type-f2558ab5917b37"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-f2558ab5917b37-236c6d"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32 / 512x256x768_4x2x1`。 GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_1sm_128x128.cu#L84)

<a id="type-6614519fe062e8"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-6614519fe062e8-2f6d57"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group / 512x256x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L87)

<a id="type-1acb3e30ac7ab1"></a> **`sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-1acb3e30ac7ab1-83024c"></a> `SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_ptr_array / 512x384x768_4x2x1`。 GEMM kernel 在此以问题形状 `gemm::ArrayProblemShape<Shape<int,int,int,int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L87)

<a id="type-c4ef6136f67438"></a> **`GemmUniversal`**。

<a id="type-c4ef6136f67438-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-c4ef6136f67438-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-c4ef6136f67438-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L113)

<a id="type-c4ef6136f67438-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L114)

<a id="type-c4ef6136f67438-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L135)

<a id="type-c4ef6136f67438-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L136)

<a id="type-c4ef6136f67438-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L175)

<a id="type-c4ef6136f67438-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L177)

<a id="type-c4ef6136f67438-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L178)

<a id="type-ed671e9d1dd2fa"></a> **`GemmUniversal`**。

<a id="type-ed671e9d1dd2fa-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-ed671e9d1dd2fa-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-ed671e9d1dd2fa-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L113)

<a id="type-ed671e9d1dd2fa-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L114)

<a id="type-ed671e9d1dd2fa-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L135)

<a id="type-ed671e9d1dd2fa-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L136)

<a id="type-ed671e9d1dd2fa-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L175)

<a id="type-ed671e9d1dd2fa-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L177)

<a id="type-ed671e9d1dd2fa-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L178)

<a id="type-bc74efabc53e98"></a> **`GemmUniversal`**。

<a id="type-bc74efabc53e98-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L98)

<a id="type-bc74efabc53e98-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L99)

<a id="type-bc74efabc53e98-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L109)

<a id="type-bc74efabc53e98-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L110)

<a id="type-bc74efabc53e98-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L124)

<a id="type-bc74efabc53e98-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L127)

<a id="type-bc74efabc53e98-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L128)

<a id="type-bc74efabc53e98-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L165)

<a id="type-bc74efabc53e98-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L167)

<a id="type-bc74efabc53e98-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L168)

<a id="type-b84cb588aa70f7"></a> **`GemmUniversal`**。

<a id="type-b84cb588aa70f7-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L98)

<a id="type-b84cb588aa70f7-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L99)

<a id="type-b84cb588aa70f7-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L109)

<a id="type-b84cb588aa70f7-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L110)

<a id="type-b84cb588aa70f7-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L124)

<a id="type-b84cb588aa70f7-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L127)

<a id="type-b84cb588aa70f7-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L128)

<a id="type-b84cb588aa70f7-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L165)

<a id="type-b84cb588aa70f7-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L167)

<a id="type-b84cb588aa70f7-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L168)

<a id="type-9c88b4c06eb533"></a> **`GemmUniversal`**。

<a id="type-9c88b4c06eb533-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-9c88b4c06eb533-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-9c88b4c06eb533-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L113)

<a id="type-9c88b4c06eb533-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L114)

<a id="type-9c88b4c06eb533-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L135)

<a id="type-9c88b4c06eb533-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L136)

<a id="type-9c88b4c06eb533-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L175)

<a id="type-9c88b4c06eb533-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L177)

<a id="type-9c88b4c06eb533-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L178)

<a id="type-83cf57349aecb4"></a> **`GemmUniversal`**。

<a id="type-83cf57349aecb4-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L98)

<a id="type-83cf57349aecb4-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L99)

<a id="type-83cf57349aecb4-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L109)

<a id="type-83cf57349aecb4-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L110)

<a id="type-83cf57349aecb4-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L124)

<a id="type-83cf57349aecb4-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L127)

<a id="type-83cf57349aecb4-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L128)

<a id="type-83cf57349aecb4-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L165)

<a id="type-83cf57349aecb4-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L167)

<a id="type-83cf57349aecb4-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L168)

<a id="type-5ebd962788e395"></a> **`GemmUniversal`**。

<a id="type-5ebd962788e395-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L98)

<a id="type-5ebd962788e395-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L99)

<a id="type-5ebd962788e395-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L109)

<a id="type-5ebd962788e395-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L110)

<a id="type-5ebd962788e395-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L124)

<a id="type-5ebd962788e395-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L127)

<a id="type-5ebd962788e395-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L128)

<a id="type-5ebd962788e395-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L165)

<a id="type-5ebd962788e395-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L167)

<a id="type-5ebd962788e395-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L168)

<a id="type-e1f125f62341f9"></a> **`GemmUniversal`**。

<a id="type-e1f125f62341f9-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L98)

<a id="type-e1f125f62341f9-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L99)

<a id="type-e1f125f62341f9-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L109)

<a id="type-e1f125f62341f9-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L110)

<a id="type-e1f125f62341f9-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L124)

<a id="type-e1f125f62341f9-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L127)

<a id="type-e1f125f62341f9-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L128)

<a id="type-e1f125f62341f9-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L165)

<a id="type-e1f125f62341f9-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L167)

<a id="type-e1f125f62341f9-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L168)

<a id="type-30529952cfcfc2"></a> **`GemmUniversal`**。

<a id="type-30529952cfcfc2-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-30529952cfcfc2-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-30529952cfcfc2-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L113)

<a id="type-30529952cfcfc2-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L114)

<a id="type-30529952cfcfc2-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L135)

<a id="type-30529952cfcfc2-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L136)

<a id="type-30529952cfcfc2-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L175)

<a id="type-30529952cfcfc2-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L177)

<a id="type-30529952cfcfc2-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L178)

<a id="type-7d05d8ff6aa7d4"></a> **`GemmUniversal`**。

<a id="type-7d05d8ff6aa7d4-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-7d05d8ff6aa7d4-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-7d05d8ff6aa7d4-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L113)

<a id="type-7d05d8ff6aa7d4-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L114)

<a id="type-7d05d8ff6aa7d4-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L135)

<a id="type-7d05d8ff6aa7d4-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L136)

<a id="type-7d05d8ff6aa7d4-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L175)

<a id="type-7d05d8ff6aa7d4-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L177)

<a id="type-7d05d8ff6aa7d4-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L178)

<a id="type-15f56764ed80a7"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-15f56764ed80a7-50f4c0"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L152)

<a id="type-89a41497f30a14"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-89a41497f30a14-50f4c0"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L152)

<a id="type-4748764586d116"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-4748764586d116-50f4c0"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L152)

<a id="type-4b75e8f81c614f"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-4b75e8f81c614f-9e1ed4"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L158)

<a id="type-4b75e8f81c614f-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L182)

<a id="type-4b75e8f81c614f-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L210)

<a id="type-4b75e8f81c614f-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L222)

<a id="type-4b75e8f81c614f-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L223)

<a id="type-4b75e8f81c614f-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L231)

<a id="type-ce792d126617ac"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-ce792d126617ac-9e1ed4"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L158)

<a id="type-ce792d126617ac-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L182)

<a id="type-ce792d126617ac-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L210)

<a id="type-ce792d126617ac-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L222)

<a id="type-ce792d126617ac-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L223)

<a id="type-ce792d126617ac-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L231)

<a id="type-492ee05709abcb"></a> **`MMA2SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)`。

<a id="type-492ee05709abcb-9e1ed4"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L158)

<a id="type-492ee05709abcb-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L182)

<a id="type-492ee05709abcb-03640a"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop2SM` 和 epilogue `CollectiveEpilogue2SM` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L210)

<a id="type-492ee05709abcb-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L222)

<a id="type-492ee05709abcb-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L223)

<a id="type-492ee05709abcb-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L231)

<a id="type-4eb504247a7f08"></a> **`SMTypeAdapter_sm103`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-4eb504247a7f08-ed9aed"></a> 元素或操作数表示 `OutElementType` 在此特化采用 `flashinfer::cutlass_dtype<T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L106)

<a id="type-4eb504247a7f08-f742b7"></a> `CTAShape` 的形状在该实例绑定为 `Shape<Int<CTA_M_>, Int<CTA_N_>, Int<CTA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L107)

<a id="type-4eb504247a7f08-59eaf4"></a> 元素或操作数表示 `ElementType` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L110)

<a id="type-4eb504247a7f08-a49d26"></a> 回写路径 `EpilogueTileType` 在此特化采用 `std::conditional_t<CTA_M_ == 128 && CTA_N_ == 256 && CTA_K_ == 768, \ Shape<_128, _64>, \ epilogue::collective::EpilogueTileAuto>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L129)

<a id="type-4eb504247a7f08-44ea5e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `SMTypeAdapter_sm103<XSM_>::MainloopSchedule`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L133)

<a id="type-8e45c5df639100"></a> **`SMTypeAdapter_sm103<_1SM_sm103>`**。

<a id="type-8e45c5df639100-8d3de4"></a> `AtomThrShape` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L57)

<a id="type-8e45c5df639100-cc2df8"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L59)

<a id="type-18be1a11586d48"></a> **`SMTypeAdapter_sm103<_2SM_sm103>`**。

<a id="type-18be1a11586d48-2a3505"></a> `AtomThrShape` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L66)

<a id="type-18be1a11586d48-0106de"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L68)

<a id="type-d7f6b6288c1da9"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-d7f6b6288c1da9-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-d7f6b6288c1da9-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L202)

<a id="type-d7f6b6288c1da9-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-f5842be139781c"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-f5842be139781c-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-f5842be139781c-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L202)

<a id="type-f5842be139781c-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-1a51fec3c281d8"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-1a51fec3c281d8-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L186)

<a id="type-1a51fec3c281d8-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L188)

<a id="type-1a51fec3c281d8-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L190)

<a id="type-50accdce02d97b"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-50accdce02d97b-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L186)

<a id="type-50accdce02d97b-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L188)

<a id="type-50accdce02d97b-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L190)

<a id="type-5ad312b55ad018"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-5ad312b55ad018-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-5ad312b55ad018-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L202)

<a id="type-5ad312b55ad018-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-e54fbfa5607c0e"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-e54fbfa5607c0e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L186)

<a id="type-e54fbfa5607c0e-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L188)

<a id="type-e54fbfa5607c0e-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L190)

<a id="type-7502dc5163131f"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-7502dc5163131f-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L186)

<a id="type-7502dc5163131f-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L188)

<a id="type-7502dc5163131f-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L190)

<a id="type-28c58c3d5f2423"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-28c58c3d5f2423-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L186)

<a id="type-28c58c3d5f2423-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L188)

<a id="type-28c58c3d5f2423-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L190)

<a id="type-c461c6284d8c4c"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-c461c6284d8c4c-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-c461c6284d8c4c-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L202)

<a id="type-c461c6284d8c4c-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-6473b82b24805d"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-6473b82b24805d-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-6473b82b24805d-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L202)

<a id="type-6473b82b24805d-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L204)

[返回SM103 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1398c80b3)
