# SM120 · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-435318a90ed45"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_pingpong / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L133)

<a id="rule-37537fcf313bb"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_pingpong / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L209)

<a id="rule-4816d9124cafe"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_cooperative / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L284)

<a id="rule-5b22f24466f4a"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_cooperative / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L360)

<a id="rule-fadf0d1f7a8df"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_pingpong / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L133)

<a id="rule-b27f2ac5e4b87"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_pingpong / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L209)

<a id="rule-0c23267c0aec7"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_cooperative / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L284)

<a id="rule-4fabb7ce462b7"></a> `SM120_Device_Gemm_e5m2t_e2m1n_e2m1t_tensorop_f32_epilogue_VS32_group_cooperative / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_mxf8_mxf4_f32_group_gemm_fusion.cu#L360)

<a id="rule-f291489676264"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L132)

<a id="rule-082b5aecf51c3"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L207)

<a id="rule-9133c4051b3cd"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_cooperative / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L281)

<a id="rule-db0a2bd57d3ff"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_cooperative / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L356)

<a id="rule-78613f651fbb2"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L132)

<a id="rule-3ef044a66ba6e"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / row_sf_128x32x128`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L204)

<a id="rule-b1ced001c0f4e"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L278)

<a id="rule-eb23336a0992f"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_cooperative / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L352)

<a id="rule-7e943d8c18687"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_cooperative / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L427)

<a id="rule-db074422c75fa"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L132)

<a id="rule-e01eb6039b560"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_pingpong / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L207)

<a id="rule-015f7da9c8d17"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_cooperative / row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L281)

<a id="rule-aca77e88d0b3c"></a> `SM120_Device_Gemm_e2m1t_e2m1n_e2m1t_tensorop_f32_epilogue_VS16_group_cooperative / silu_row_sf`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_group_gemm_fusion.cu#L356)

<a id="rule-786891919443d"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_void_f32_tensor_op / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L107)

<a id="rule-f9a670d1ffe3b"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_void_f16_tensor_op / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L158)

<a id="rule-7ec3b3767d384"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L209)

<a id="rule-28030e9ded860"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_tensor_op_f16 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L260)

<a id="rule-a87e6d23e20d9"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_void_f32_tensor_op / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L107)

<a id="rule-e096b366798a0"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_void_f16_tensor_op / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L158)

<a id="rule-17e287337ef12"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L209)

<a id="rule-3935f3216fe99"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f16n_tensor_op_f16 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f16_tensor_op.cu#L260)

<a id="rule-13e1610baf165"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L107)

<a id="rule-47eb684473324"></a> `SM120_Device_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f4_f32_tensor_op.cu#L107)

<a id="rule-0e71976377785"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L107)

<a id="rule-741feea17778b"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L158)

<a id="rule-22dd2cceb7d58"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L107)

<a id="rule-234a658c974c6"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op.cu#L158)

<a id="rule-ebd02cd912ec9"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_fe2m3n / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L109)

<a id="rule-6ed6687d0a644"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_fe2m3n / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L111)

<a id="rule-5872ffd0cd813"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_fe2m1t / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L162)

<a id="rule-6aedd16601454"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_fe2m1t / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L164)

<a id="rule-32f56c0680057"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_fe2m3n / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L109)

<a id="rule-878fc87c90069"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f16n_tensor_op_fe2m3n / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L111)

<a id="rule-010825d19e114"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_fe2m1t / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L162)

<a id="rule-0d08a83a9c339"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_fe2m1t / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f16_tensor_op_narrow_output.cu#L164)

<a id="rule-73144d7069858"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L107)

<a id="rule-a8349c3518a6f"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L158)

<a id="rule-24878746097af"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L107)

<a id="rule-92f17852d6a12"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op.cu#L158)

<a id="rule-cb4678a81e591"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_fe2m3n / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L109)

<a id="rule-5a3cd7b6f0ab6"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_fe2m3n / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L111)

<a id="rule-4f0c19e9ab315"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_fe2m1t / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L161)

<a id="rule-b5b2f79206635"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_fe2m1t / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L163)

<a id="rule-d44f0f16596c1"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_fe2m3n / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L109)

<a id="rule-5d2147478f2ce"></a> `SM120_Device_Gemm_fe2m1t_fe3m2n_f32n_tensor_op_fe2m3n / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L111)

<a id="rule-af96c358d8b92"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_fe2m1t / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L161)

<a id="rule-2a7cfcf4a51ea"></a> `SM120_Device_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_fe2m1t / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f6_f32_tensor_op_narrow_output.cu#L163)

<a id="rule-288ce7ed8cb7c"></a> `SM120_Device_Gemm_fe2m1t_fe5m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L107)

<a id="rule-f0a883f31a464"></a> `SM120_Device_Gemm_fe4m3t_fe2m1n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L158)

<a id="rule-e9e8f9a54057f"></a> `SM120_Device_Gemm_fe2m1t_fe5m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L107)

<a id="rule-b1e57f7a23f6c"></a> `SM120_Device_Gemm_fe4m3t_fe2m1n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f16_tensor_op.cu#L158)

<a id="rule-f3f42d2674f8a"></a> `SM120_Device_Gemm_fe2m1t_fe5m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L107)

<a id="rule-4379bdec7c2ff"></a> `SM120_Device_Gemm_fe4m3t_fe2m1n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L158)

<a id="rule-44f4327e3c80b"></a> `SM120_Device_Gemm_fe2m1t_fe5m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L107)

<a id="rule-5b3f536167e8b"></a> `SM120_Device_Gemm_fe4m3t_fe2m1n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f4_f8_f32_tensor_op.cu#L158)

<a id="rule-1df0995df19df"></a> `SM120_Device_Gemm_fe3m2t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L107)

<a id="rule-9d1b85ce60645"></a> `SM120_Device_Gemm_fe3m2t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f16_tensor_op.cu#L107)

<a id="rule-12e91288b693b"></a> `SM120_Device_Gemm_fe3m2t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L107)

<a id="rule-adb684a247745"></a> `SM120_Device_Gemm_fe3m2t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f6_f32_tensor_op.cu#L107)

<a id="rule-91791eb60c603"></a> `SM120_Device_Gemm_fe3m2t_fe4m3n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L107)

<a id="rule-4c2a6625720d3"></a> `SM120_Device_Gemm_fe4m3t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L158)

<a id="rule-0834eaa04c1a8"></a> `SM120_Device_Gemm_fe3m2t_fe4m3n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L107)

<a id="rule-6c61956fd54da"></a> `SM120_Device_Gemm_fe4m3t_fe3m2n_f16n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f16_tensor_op.cu#L158)

<a id="rule-85935775e2a0b"></a> `SM120_Device_Gemm_fe3m2t_fe4m3n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L107)

<a id="rule-01a8caf93c81b"></a> `SM120_Device_Gemm_fe4m3t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L158)

<a id="rule-c25160eac2ccf"></a> `SM120_Device_Gemm_fe3m2t_fe4m3n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L107)

<a id="rule-ee60b1163bc1d"></a> `SM120_Device_Gemm_fe4m3t_fe3m2n_f32n_tensor_op_f32 / 128x64x128_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f6_f8_f32_tensor_op.cu#L158)

<a id="rule-efabb49f6547f"></a> `SM120_Device_Gemm_fe4m3t_fe4m3n_f16n_tensor_op_f32 / 128x64x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L106)

<a id="rule-7b875dd8dba67"></a> `SM120_Device_Gemm_fe4m3t_fe4m3n_f16n_tensor_op_f32 / 128x64x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f16_tensor_op.cu#L106)

<a id="rule-0319c1bf49ba2"></a> `SM120_Device_Gemm_fe4m3t_fe4m3n_f32n_tensor_op_f32 / 128x64x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op.cu#L106)

<a id="rule-f9a59467517f1"></a> `SM120_Device_Gemm_fe4m3t_fe4m3n_f32n_tensor_op_f32 / 128x64x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op.cu#L106)

<a id="rule-e8c4f7356b937"></a> `SM120_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_f32_group_pingpong / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestSmall<Gemm>(1.0, 0.5)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L111)

<a id="rule-dabf9562dedf8"></a> `SM120_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_f32_group_pingpong / 128x64x128_1x1x1`。测试驱动 `test::gemm::device::TestSmall<Gemm>(1.0, 0.5)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L159)

<a id="rule-081857ebfd161"></a> `SM120_Device_Gemm_e4m3t_e4m3n_bf16t_tensorop_f32_group_pingpong / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestSmall<Gemm>(1.0, 0.5)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L207)

<a id="rule-7e573aeb842a3"></a> `SM120_Device_Gemm_e4m3t_e5m2n_f32t_tensorop_f32_group_pingpong / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestSmall<Gemm>(1.0, 0.5)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L255)

<a id="rule-9278e3b02e88b"></a> `SM120_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_f32_group_cooperative / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestSmall<Gemm>(1.0, 0.5)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L307)

<a id="rule-89e6dd5470cbb"></a> `SM120_Device_Gemm_e4m3t_e4m3n_bf16t_tensorop_f32_group_cooperative / 128x128x128_1x1x1`。测试驱动 `test::gemm::device::TestSmall<Gemm>(1.0, 0.5)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_tensorop_gemm/sm120_gemm_f8_f8_f32_tensor_op_group_gemm.cu#L355)

<a id="rule-2a3f3fff26942"></a> `benchmark_sm120_cluster`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_sm120_cluster.py#L265)

<a id="rule-3228d832ac2e8"></a> `::mma`。测试失败的条件是该谓词不成立：`is_rmem<FrgTensorC>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1001)

<a id="rule-5664f5898b54e"></a> `::mma`。测试失败的条件是该谓词不成立：`is_rmem<FrgTensorC>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1002)

<a id="rule-6e586dbfba94f"></a> `::mma`。测试失败的条件是该谓词不成立：`is_rmem<FrgTensorC>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1002)

<a id="rule-59204d7918a94"></a> `::mma`。测试失败的条件是该谓词不成立：`is_rmem<FrgTensorC>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L1002)

<a id="rule-ef780f2788bbb"></a> `::mma_unpack`。测试失败的条件是该谓词不成立：`decltype(cosize(layout(SFA))){} == size<2>(Shape_MNK{}) / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120.hpp#L88)

<a id="rule-c2f36534fd34e"></a> `::mma_unpack`。测试失败的条件是该谓词不成立：`decltype(cosize(layout(SFA))){} == size<2>(Shape_MNK{}) / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L88)

<a id="rule-23b166318134a"></a> `::mma_unpack`。测试失败的条件是该谓词不成立：`decltype(cosize(layout(SFB))){} == size<2>(Shape_MNK{}) / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm120.hpp#L89)

<a id="rule-05ac994456746"></a> `::mma_unpack`。测试失败的条件是该谓词不成立：`decltype(cosize(layout(SFB))){} == size<2>(Shape_MNK{}) / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L89)

<a id="rule-8917b1f76f00d"></a> `DenseGemmKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L405)

<a id="rule-64f69c0fa14d0"></a> `DenseGemmKernel._make_cpasync_tiled_copy`。断言要求 `self.num_threads_per_warp % t_shape_dim_1` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L716)

<a id="rule-4bca742f5d3f9"></a> `DenseGemmKernel._setup_attributes`。断言要求 `self.epi_stage` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L343)

<a id="rule-8abbfaf834132"></a> `DenseGemmKernel._thrfrg_SFA`。断言要求 `cute.rank(sfa_tensor)` 至少为 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L567)

<a id="rule-26e3b30bb6727"></a> `DenseGemmKernel._thrfrg_SFB`。断言要求 `cute.rank(sfb_tensor)` 至少为 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L602)

<a id="rule-fe70a9a1d403a"></a> `DenseGemmKernel.can_implement`。返回 `False` 的分支条件为 `ab_dtype` 不等于 `cutlass.Float4E2M1FN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2385)

[返回SM120 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-261ba1053)
