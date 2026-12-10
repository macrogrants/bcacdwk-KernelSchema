# SM90 · 输入与测试条件（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6613d9517459b"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array / 128x128x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array.cu#L119)

<a id="rule-0150cb4829e78"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L117)

<a id="rule-08e52988ab5ca"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L119)

<a id="rule-e8fc95dd2f138"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L117)

<a id="rule-9d136d5ad6b9c"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong / 128x128x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L119)

<a id="rule-f108d8e0170ad"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32 / 128x128x64_1x1x1_warpspecialized`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L96)

<a id="rule-07c7a6b28680b"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32 / 128x128x64_1x2x1_cooperative`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L135)

<a id="rule-54ca4d5bbf018"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32 / 128x128x64_2x1x1_pingpong`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L174)

<a id="rule-387daad501cda"></a> `SM90_Device_Sparse_Gemm_bf16t_bf16n_f32t_tensorop_f32 / 128x128x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L213)

<a id="rule-5ba58c5a911f5"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f16t_tensorop_f16 / 128x128x32_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L252)

<a id="rule-5dcdacc113c83"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32 / 128x128x64_1x1x1_warpspecialized`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L96)

<a id="rule-d42b999b952a8"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32 / 128x128x64_1x2x1_cooperative`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L135)

<a id="rule-badfd9882a044"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f32t_tensorop_f32 / 128x128x64_2x1x1_pingpong`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L174)

<a id="rule-2e7bc8641bdd9"></a> `SM90_Device_Sparse_Gemm_bf16t_bf16n_f32t_tensorop_f32 / 128x128x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L213)

<a id="rule-aa15c34f39023"></a> `SM90_Device_Sparse_Gemm_f16t_f16n_f16t_tensorop_f16 / 128x128x32_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f16_f16_f32_tensor_op_f32.cu#L252)

<a id="rule-e378a2537048b"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L96)

<a id="rule-6bcf33ec4a462"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x128_1x1x1_warpspecialized`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L135)

<a id="rule-02d28fdaf5a3c"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x128_1x1x1_warpspecialized_fastaccum`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L174)

<a id="rule-a03429db4d7ea"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x256_1x2x1_cooperative`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L213)

<a id="rule-bb30cac47346f"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x256_1x2x1_cooperative_fastaccum`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L252)

<a id="rule-8fce07c4a70ad"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x64_2x1x1_pingpong`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L291)

<a id="rule-f8b3c903eabdf"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x64_2x1x1_pingpong_fastaccum`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L330)

<a id="rule-10dedcff7b63f"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L96)

<a id="rule-0965257355063"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x128_1x1x1_warpspecialized`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L135)

<a id="rule-cadc23807f241"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x128_1x1x1_warpspecialized_fastaccum`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L174)

<a id="rule-1ec2841ed6c4e"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x256_1x2x1_cooperative`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L213)

<a id="rule-ec973f8be62da"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x256_1x2x1_cooperative_fastaccum`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L252)

<a id="rule-c4f9edec7746f"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x64_2x1x1_pingpong`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L291)

<a id="rule-741808f2342d8"></a> `SM90_Device_Sparse_Gemm_e4m3t_e5m2n_f32t_tensorop_f32 / 128x128x64_2x1x1_pingpong_fastaccum`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_f8_f8_f32_tensor_op_f32.cu#L330)

<a id="rule-14bf5f90f0b0f"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L96)

<a id="rule-b1f81b85cc29d"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x128_1x1x1_warpspecialized`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L135)

<a id="rule-bc1beffd951db"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x256_1x2x1_cooperative`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L174)

<a id="rule-0d8e729bb143b"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x64_2x1x1_pingpong`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L213)

<a id="rule-adc4fa714caf4"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L96)

<a id="rule-4ec4d9e48bd7b"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x128_1x1x1_warpspecialized`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L135)

<a id="rule-3a8448b72f93e"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x256_1x2x1_cooperative`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L174)

<a id="rule-1e3b00e1e1c67"></a> `SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32 / 128x128x64_2x1x1_pingpong`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L213)

<a id="rule-b2669612b1362"></a> `SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32 / 128x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L96)

<a id="rule-9e7ff769ed948"></a> `SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32 / 128x128x64_1x1x1_warpspecialized`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L135)

<a id="rule-86a5980e0b676"></a> `SM90_Device_Sparse_Gemm_tf32t_tf32n_f32t_tensorop_f32 / 128x128x32_1x2x1_cooperative`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L174)

<a id="rule-7c7ec07bc1491"></a> `SM90_Device_Sparse_Gemm_tf32t_tf32n_f32t_tensorop_f32 / 128x128x16_2x1x1_pingpong`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L213)

<a id="rule-cbd9c30156613"></a> `SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32 / 128x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L96)

<a id="rule-6d8e390068e03"></a> `SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32 / 128x128x64_1x1x1_warpspecialized`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L135)

<a id="rule-d887336516223"></a> `SM90_Device_Sparse_Gemm_tf32t_tf32n_f32t_tensorop_f32 / 128x128x32_1x2x1_cooperative`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L174)

<a id="rule-1a542cf4ac3ff"></a> `SM90_Device_Sparse_Gemm_tf32t_tf32n_f32t_tensorop_f32 / 128x128x16_2x1x1_pingpong`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L213)

<a id="rule-e4633e991ad39"></a> `SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16 / 8x8x8x8x8x8`。测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L159)

<a id="rule-2f3919d4fee6a"></a> `SM90_Device_Gett_f16t_f16n_f16n_tensor_op_gmma_f16 / 8x8x8x8x8x8`。测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gett_f16_f16_f16_tensor_op.cu#L159)

<a id="rule-cc4f2dfc27798"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L98)

<a id="rule-dedb4368414a7"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 64x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L145)

<a id="rule-a1e2ba6b9e751"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 64x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L192)

<a id="rule-1b9b75ba0dced"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 64x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L239)

<a id="rule-ca770c2f68425"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L291)

<a id="rule-64bba0f1d7ac0"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 128x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L338)

<a id="rule-b977c9521866c"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 128x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L385)

<a id="rule-28c943f077d49"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 128x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L432)

<a id="rule-c8a9b6d6fbc8a"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L98)

<a id="rule-2334d5133719b"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 64x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L145)

<a id="rule-e29e39863392c"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 64x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L192)

<a id="rule-c958fb7bf4892"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 64x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L239)

<a id="rule-877cacdf8269c"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L291)

<a id="rule-3d6fa73904584"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 128x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L338)

<a id="rule-1fabfd312f061"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 128x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L385)

<a id="rule-0e0d22f22a574"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f16 / 128x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L432)

<a id="rule-6785bcd634ba6"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L98)

<a id="rule-c69d6a81e17a5"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L145)

<a id="rule-6777f37112bf6"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L192)

<a id="rule-b4918ea1d87aa"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L239)

<a id="rule-8134b29925773"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L290)

<a id="rule-7d3e047294390"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L337)

<a id="rule-00db0725655a2"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L384)

<a id="rule-9e76d44103e67"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L431)

<a id="rule-d58a2880dabf4"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L98)

<a id="rule-b20c643281628"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L145)

<a id="rule-e231b76a5f62e"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L192)

<a id="rule-65e1f0a2fcc1a"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L239)

<a id="rule-2fe6e4254f2f6"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L290)

<a id="rule-78f0657fc4004"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L337)

<a id="rule-d38ee9e88ef8c"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L384)

<a id="rule-07fabe20112b8"></a> `SM90_device_conv2d_fprop_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L431)

<a id="rule-7263baf82da96"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 64x64x32_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L98)

<a id="rule-e0d5b94673b95"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 64x64x32_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L145)

<a id="rule-209b4fa57e1df"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 64x64x32_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L192)

<a id="rule-de7526ad200f4"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 64x64x32_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L239)

<a id="rule-ca4766b47dd35"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 128x64x32_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L290)

<a id="rule-0aef6e91e580b"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 128x64x32_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L337)

<a id="rule-9bb56ed7d68c0"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 128x64x32_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L384)

<a id="rule-350e1b4e54a82"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 128x64x32_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L431)

<a id="rule-2ec24c41ee0e7"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 64x64x32_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L98)

<a id="rule-34b855917358f"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 64x64x32_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L145)

<a id="rule-eb3a27377646f"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 64x64x32_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L192)

<a id="rule-acaa1edb77d14"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 64x64x32_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L239)

<a id="rule-34c4859213bbf"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 128x64x32_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L290)

<a id="rule-c674aa5b559a8"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 128x64x32_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L337)

<a id="rule-df6b48683fcfc"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 128x64x32_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L384)

<a id="rule-19f987672949e"></a> `SM90_device_conv2d_fprop_implicitgemm_tf32nhwc_tf32nhwc_f32nhwc_tensor_op_f32 / 128x64x32_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>( 1.0, 1.0)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_tf32_tf32_f32_tensorop_f32.cu#L431)

<a id="rule-abde95fc92ebc"></a> `SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L99)

<a id="rule-d452c3354e261"></a> `SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16 / 64x64x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L144)

<a id="rule-d38f392192f3a"></a> `SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16 / 64x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L189)

<a id="rule-b38cbf9615d9c"></a> `SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16 / 64x64x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L234)

<a id="rule-535764c81a3a9"></a> `SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L284)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
