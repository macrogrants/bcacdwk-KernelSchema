# SM100 · 输入与测试条件（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9ba0a9f7609aa"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 128x256x256_2x1x1_1sm_auto`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16.cu#L520)

<a id="rule-5b29787c5abf0"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 256x192x256_2x4x1_2sm_auto`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16.cu#L593)

<a id="rule-ce90091c4c71f"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 256x256x256_2x4x1_2sm_auto`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16.cu#L664)

<a id="rule-8e82dc02949db"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 128x128x256_4x2x1_1sm_auto_runtime_dtypes`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L136)

<a id="rule-f08dbae877bf3"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 256x128x256_2x4x1_2sm_auto_runtime_dtypes`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L207)

<a id="rule-4e2a7771a4832"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 128x128x256_1x4x1_1sm_auto_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L288)

<a id="rule-56818296aa559"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 256x128x256_2x2x1_2sm_auto_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L363)

<a id="rule-6ab401b949855"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 128x128x256_4x2x1_1sm_auto_runtime_dtypes`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L136)

<a id="rule-d5dc471148f0e"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 256x128x256_2x4x1_2sm_auto_runtime_dtypes`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L207)

<a id="rule-8a12ff1050e50"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 128x128x256_1x4x1_1sm_auto_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L288)

<a id="rule-bbd55cd877384"></a> `SM100Only_Device_Gemm_NVue4m3xe2m1t_NVue4m3xe2m1n_bf16t_bf16t_bstensorop_f32 / 256x128x256_2x2x1_2sm_auto_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_bf16_bf16_features.cu#L363)

<a id="rule-7621482509787"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1t_outputVs16_bstensorop_1sm_f32 / 128x128x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L165)

<a id="rule-e8c3b2b3a4981"></a> `SM100Only_Device_Gemm_ue4m3xe2m1t_ue4m3xe2m1n_ue4m3xe2m1t_outputVs16_bstensorop_2sm_f32 / 256x128x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L252)

<a id="rule-f78c530b21796"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1t_outputVs32_bstensorop_1sm_f32 / 128x128x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L341)

<a id="rule-2b08c2e04b388"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1n_outputVs16_bstensorop_1sm_f32_bias_relu / 128x128x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L425)

<a id="rule-7507437f8ed4c"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1t_outputVs16_bstensorop_1sm_f32 / 128x128x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L165)

<a id="rule-837be0dfd8916"></a> `SM100Only_Device_Gemm_ue4m3xe2m1t_ue4m3xe2m1n_ue4m3xe2m1t_outputVs16_bstensorop_2sm_f32 / 256x128x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L252)

<a id="rule-c71250722e5b9"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1t_outputVs32_bstensorop_1sm_f32 / 128x128x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L341)

<a id="rule-2f15184c53d72"></a> `SM100Only_Device_Gemm_ue8m0xe2m1t_ue8m0xe2m1n_ue8m0xe2m1n_outputVs16_bstensorop_1sm_f32_bias_relu / 128x128x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_tensorop_gemm/nvf4_nvf4_f16_nvfp4_epilogue.cu#L425)

<a id="rule-26cfc7dbd2c37"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 512x256x256_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L109)

<a id="rule-f89b80dc6b2bd"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 256x384x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L159)

<a id="rule-1b58a844e82ff"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 256x512x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L209)

<a id="rule-4f8f732b6afd8"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_group / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L259)

<a id="rule-50b474b5e03eb"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_group / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L309)

<a id="rule-700de248e5190"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group_nosmem / 512x256x256_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L109)

<a id="rule-e8a6bac70e04f"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 512x256x256_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L159)

<a id="rule-867ed9f4bf6b9"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 256x384x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L209)

<a id="rule-d658b1d1ad5f1"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 256x512x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L259)

<a id="rule-da285eda19759"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_group_nosmem / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L309)

<a id="rule-9da7206ca7581"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_group / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L359)

<a id="rule-ce5d9017956a4"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_group / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L409)

<a id="rule-dbc02573dd933"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group_nosmem / 512x256x256_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L109)

<a id="rule-ebae496377f81"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 512x256x256_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L159)

<a id="rule-01452172579ba"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 256x384x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L209)

<a id="rule-18d8ab8db8126"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_group / 256x512x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L259)

<a id="rule-258954c6b74fb"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_group_nosmem / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L309)

<a id="rule-7c35ac41960d3"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_group / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L359)

<a id="rule-d5f9e0775dbdd"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_group / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_group_gemm.cu#L409)

<a id="rule-e1537701bd784"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_ptr_array / 512x256x256_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L109)

<a id="rule-42573e1a37707"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_ptr_array / 256x384x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L159)

<a id="rule-6ddbcf8eef12e"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_ptr_array / 256x512x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L209)

<a id="rule-240622668711c"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_ptr_array / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L259)

<a id="rule-a18f0ad20d10d"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_ptr_array / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L309)

<a id="rule-acdd8d75bbd14"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_ptr_array / 512x256x256_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L109)

<a id="rule-41647687c90f7"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_ptr_array / 256x384x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L159)

<a id="rule-ece07651bc249"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_1sm_f32_ptr_array / 256x512x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L209)

<a id="rule-b05f056bfa81c"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_ptr_array / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L259)

<a id="rule-de2afc1be49c2"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32n_tensorop_2sm_f32_ptr_array / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f4_f4_f32_tensor_op_f32_ptr_array.cu#L309)

<a id="rule-e995501638448"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_1sm_f32_ptr_array / 128x128x256_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L109)

<a id="rule-739888993b5e4"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_1sm_f32_ptr_array / 256x512x256_2x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L159)

<a id="rule-6a5fa13893048"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_1sm_f32_ptr_array / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L209)

<a id="rule-fa23189ed49e3"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_1sm_f32_ptr_array / 512x1024x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L259)

<a id="rule-cb2929536bb37"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_2sm_f32_ptr_array / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L309)

<a id="rule-a964862c07dda"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_2sm_f32_ptr_array / 512x512x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L359)

<a id="rule-6b7f8f3593074"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_2sm_f32_ptr_array / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L409)

<a id="rule-267028df26ae3"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_2sm_f32_ptr_array / 512x1024x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L459)

<a id="rule-2c6814b20d203"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_1sm_f32_ptr_array / 128x128x256_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L109)

<a id="rule-e7d77d9a980db"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_1sm_f32_ptr_array / 256x512x256_2x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L159)

<a id="rule-27be972773410"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_1sm_f32_ptr_array / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L209)

<a id="rule-bf1917b64f918"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_1sm_f32_ptr_array / 512x1024x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L259)

<a id="rule-aeaca5bb66e31"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_2sm_f32_ptr_array / 256x256x256_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L309)

<a id="rule-35e475832e45d"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_2sm_f32_ptr_array / 512x512x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L359)

<a id="rule-e2091d3226349"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32n_tensorop_2sm_f32_ptr_array / 512x768x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L409)

<a id="rule-8863ac75f44ae"></a> `SM100_Device_Gemm_e2m3t_e2m3n_f32t_tensorop_2sm_f32_ptr_array / 512x1024x256_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f6_f6_f32_tensor_op_f32_ptr_array.cu#L459)

<a id="rule-5709bc7e7987d"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4 / 64x128x64_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L95)

<a id="rule-cdff8dd26bea9"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4 / 128x128x64_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L132)

<a id="rule-357587c8dad02"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align4 / 64x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L169)

<a id="rule-2875e5b98ccc7"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align4 / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L206)

<a id="rule-d3af191a57055"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4 / 64x128x64_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L95)

<a id="rule-6236ed5396c24"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4 / 128x128x64_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L132)

<a id="rule-623c1cf97b5ee"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align4 / 64x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L169)

<a id="rule-38e1dfda2ef26"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_align4 / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx.cu#L206)

<a id="rule-72aaa1daaeb0a"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4_StreamK / 64x128x64_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx_streamK.cu#L95)

<a id="rule-056abc3fa8ade"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3t_tensorop_1sm_f32_align4_StreamK / 64x128x64_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_alignx_streamK.cu#L95)

<a id="rule-00fc74048b614"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_group / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L105)

<a id="rule-3117ee3449fc9"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_group / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L151)

<a id="rule-f20a9ce3bdccf"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L197)

<a id="rule-500bcda55c503"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_e4m3n_tensorop_1sm_f32_group / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L243)

<a id="rule-6a598ba767a96"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_e4m3n_tensorop_1sm_f32_group / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L289)

<a id="rule-52b108cc59883"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_e4m3n_tensorop_2sm_f32_group / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L335)

<a id="rule-a4dadda8ba307"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L381)

<a id="rule-98bc0c398c588"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1_silu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L428)

<a id="rule-bca0db72f21eb"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1_voidC_silu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L474)

<a id="rule-c8e090f13590f"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_group / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L105)

<a id="rule-af85ea2b4c0b9"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_group / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L151)

<a id="rule-1cd085040203a"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L197)

<a id="rule-23c507932f6bf"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_e4m3n_tensorop_1sm_f32_group / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L243)

<a id="rule-ec3daa49f2db8"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_e4m3n_tensorop_1sm_f32_group / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L289)

<a id="rule-70be3bbe0b898"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_e4m3n_tensorop_2sm_f32_group / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L335)

<a id="rule-1933ffa265a15"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L381)

<a id="rule-e8d2a044a4dd9"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1_silu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L428)

<a id="rule-cff77f6456704"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1_voidC_silu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_group_gemm.cu#L474)

<a id="rule-d381dfef68e25"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_ptr_array / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L110)

<a id="rule-d1e7ad5007983"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_ptr_array / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L157)

<a id="rule-206eff78cf584"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_ptr_array / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L204)

<a id="rule-b2ca3d8a785b8"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_ptr_array / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L251)

<a id="rule-82e5bc1494ccc"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3n_tensorop_1sm_f32_ptr_array / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L298)

<a id="rule-4f0a3ea611df2"></a> `SM100_Device_Gemm_e4m3n_e4m3n_e4m3n_tensorop_1sm_f32_ptr_array / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L345)

<a id="rule-57479390b7585"></a> `SM100_Device_Gemm_e4m3t_e4m3t_e4m3n_tensorop_2sm_f32_ptr_array / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L392)

<a id="rule-3e68d3d06ac26"></a> `SM100_Device_Gemm_e4m3t_e4m3t_e4m3t_tensorop_2sm_f32_ptr_array / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L439)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
