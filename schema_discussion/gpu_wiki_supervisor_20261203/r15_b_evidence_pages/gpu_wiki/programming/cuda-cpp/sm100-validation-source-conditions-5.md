# SM100 · 输入与测试条件（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-39c8b031d2049"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_relu__batch_alpha_beta0 / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_s32_batch_alpha_beta.cu#L216)

<a id="rule-271ebfb712f88"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_bias_relu / 128x64x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_bias_relu.cu#L110)

<a id="rule-4e4cca1a22a5d"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_bias_relu / 512x128x128_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_bias_relu.cu#L164)

<a id="rule-fc159cddcfdc2"></a> `SM100_Device_Gemm_s8t_s8n_s32n_tensorop_1cta_s32_bias_relu / 64x256x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_bias_relu.cu#L219)

<a id="rule-45555cc37b7e8"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_2cta_s32_bias_relu / 128x1024x128_2x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_bias_relu.cu#L274)

<a id="rule-87dc917edebdb"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_vector_alpha_beta / 128x64x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta.cu#L115)

<a id="rule-04821d323bfbe"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_vector_alpha_beta / 512x128x128_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta.cu#L169)

<a id="rule-fd2afbe548b43"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_vector_alpha_beta / 64x256x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta.cu#L223)

<a id="rule-65f27825453b9"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_vector_alpha_beta / 128x1024x128_2x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_i8_i8_i8_tensor_op_s32_vector_alpha_beta.cu#L277)

<a id="rule-2ef51d64d9c8d"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L144)

<a id="rule-62f80a2e8fbdf"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_gelu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L227)

<a id="rule-f5c5f79eb91b0"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_relu_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L322)

<a id="rule-c5123ec992b4c"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_gelu_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L410)

<a id="rule-de65cdd4643f9"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_dbias_drelu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L504)

<a id="rule-4f9a761e3ef90"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_dbias_dgelu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L592)

<a id="rule-81a3381fe9cbe"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L144)

<a id="rule-cd27702e2c022"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_gelu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L227)

<a id="rule-346ad42f29ee6"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_relu_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L322)

<a id="rule-93302653642e5"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_bias_gelu_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L410)

<a id="rule-bc68939bb943e"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_dbias_drelu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L504)

<a id="rule-9c52b73aa5609"></a> `SM100Only_Device_Gemm_f16t_f16n_f16t_f16t_tensor_op_f32 / 128x128x64_1x2x1_1sm_dbias_dgelu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_f16_f16_fusion.cu#L592)

<a id="rule-edbde5ae23233"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 64x64x64_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L130)

<a id="rule-2c3c1dd4bb144"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32t_tensor_op_f32 / 64x128x64_1x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L201)

<a id="rule-35be3df96ca93"></a> `SM100Only_Device_Gemm_f16n_f16n_void_f32t_tensor_op_f32 / 128x64x64_1x8x1_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L276)

<a id="rule-63ca4ad49df2a"></a> `SM100Only_Device_Gemm_f16t_f16t_void_f32n_tensor_op_f32 / 128x128x64_2x8x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L347)

<a id="rule-9c98320ca65d5"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 128x64x64_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L423)

<a id="rule-ba47a2bf929e0"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 128x128x64_16x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L495)

<a id="rule-fe2cd19e49450"></a> `SM100Only_Device_Gemm_f16n_f16n_void_f32n_tensor_op_f32 / 256x64x64_4x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L566)

<a id="rule-39b070c848ca8"></a> `SM100Only_Device_Gemm_f16t_f16t_void_f32n_tensor_op_f32 / 256x256x64_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L637)

<a id="rule-e12e3f9601c18"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 64x64x64_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L130)

<a id="rule-a78edf1f5a50a"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32t_tensor_op_f32 / 64x128x64_1x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L201)

<a id="rule-9025e346340a6"></a> `SM100Only_Device_Gemm_f16n_f16n_void_f32t_tensor_op_f32 / 128x64x64_1x8x1_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L276)

<a id="rule-c1941b7f53c6e"></a> `SM100Only_Device_Gemm_f16t_f16t_void_f32n_tensor_op_f32 / 128x128x64_2x8x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L347)

<a id="rule-dcc2e6c2de5de"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 128x64x64_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L423)

<a id="rule-ee08a0d08f9de"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 128x128x64_16x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L495)

<a id="rule-4e9f913f1bd8f"></a> `SM100Only_Device_Gemm_f16n_f16n_void_f32n_tensor_op_f32 / 256x64x64_4x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L566)

<a id="rule-dabec0e5fdfd3"></a> `SM100Only_Device_Gemm_f16t_f16t_void_f32n_tensor_op_f32 / 256x256x64_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32.cu#L637)

<a id="rule-4f50f50d3167b"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 64x8x64_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L127)

<a id="rule-42279df0fcc4a"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 64x8x64_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L199)

<a id="rule-f2cf4113487ce"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 128x8x64_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L271)

<a id="rule-041e79bf456d7"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 128x16x64_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L343)

<a id="rule-293414b1514b7"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 128x16x64_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L415)

<a id="rule-b4517978b2d68"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 256x16x64_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L487)

<a id="rule-fdfd09e09443d"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 256x16x64_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L559)

<a id="rule-1bd9f4e567ab6"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 64x8x64_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L127)

<a id="rule-8971d96dc7693"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 64x8x64_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L199)

<a id="rule-3cdf35e1e4fa8"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 128x8x64_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L271)

<a id="rule-4f59542135ce9"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 128x16x64_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L343)

<a id="rule-d729d58312266"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 128x16x64_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L415)

<a id="rule-e7d45ef295967"></a> `SM100Only_Device_Gemm_f16t_f16n_void_f32n_tensor_op_f32 / 256x16x64_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L487)

<a id="rule-913edddb02b54"></a> `SM100Only_Device_Gemm_f16n_f16t_void_f32n_tensor_op_f32 / 256x16x64_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f16_f16_void_f32_narrow_mma_n.cu#L559)

<a id="rule-6daa551ce2635"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_e4m3t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L142)

<a id="rule-60868b2c4f1c8"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_f32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L226)

<a id="rule-71f19703ff0ef"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_e4m3t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu_amax_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L324)

<a id="rule-ea38d2be26485"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_f32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu_amax_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L416)

<a id="rule-412bbad27b940"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_e4m3t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L144)

<a id="rule-f8ac29719b830"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_f32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L228)

<a id="rule-a03b05a5a4fb6"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_e4m3t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu_amax_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L326)

<a id="rule-8ae6ee25e9dca"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_f32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu_amax_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L418)

<a id="rule-fb1c77fb8e9d4"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_e4m3t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L142)

<a id="rule-1b76e246cd0fe"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_f32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L226)

<a id="rule-7a273965324e3"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_e4m3t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu_amax_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L324)

<a id="rule-a5afb538f74b3"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f16t_f32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_bias_relu_amax_aux`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_f16_f8_fusion.cu#L416)

<a id="rule-7e4f5b087d6e4"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 64x8x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L127)

<a id="rule-be87ba8bb2aeb"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_bf16n_tensor_op_f32 / 64x8x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L199)

<a id="rule-e02ce80813ebc"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_bf16n_tensor_op_f32 / 64x16x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L271)

<a id="rule-6ef13208e6571"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 128x8x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L343)

<a id="rule-958d20132099f"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_bf16n_tensor_op_f32 / 128x8x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L415)

<a id="rule-0e47eb7cf38cb"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_bf16n_tensor_op_f32 / 128x16x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L487)

<a id="rule-89a9cd34e4ac1"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 128x16x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L559)

<a id="rule-de6dda135335f"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_bf16n_tensor_op_f32 / 128x16x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L631)

<a id="rule-9758f12958173"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_bf16n_tensor_op_f32 / 128x32x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L703)

<a id="rule-fcdfd5eab0f5c"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 256x16x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L775)

<a id="rule-124aa987d96cd"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_bf16n_tensor_op_f32 / 256x16x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L847)

<a id="rule-0a64618334f74"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_bf16n_tensor_op_f32 / 256x32x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L919)

<a id="rule-d75438d64de98"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 64x8x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L127)

<a id="rule-a2707a257d643"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_bf16n_tensor_op_f32 / 64x8x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L199)

<a id="rule-45765abe724b4"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_bf16n_tensor_op_f32 / 64x16x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L271)

<a id="rule-d59079bb34d2c"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 128x8x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L343)

<a id="rule-90a55066939a3"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_bf16n_tensor_op_f32 / 128x8x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L415)

<a id="rule-8ab2932543c8e"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_bf16n_tensor_op_f32 / 128x16x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L487)

<a id="rule-e77e5dc8dbf06"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 128x16x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L559)

<a id="rule-91c748ad60715"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_bf16n_tensor_op_f32 / 128x16x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L631)

<a id="rule-ae68d7fc23766"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_bf16n_tensor_op_f32 / 128x32x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L703)

<a id="rule-0fbadf543511d"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_bf16n_tensor_op_f32 / 256x16x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L775)

<a id="rule-65b25fc376e86"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_bf16n_tensor_op_f32 / 256x16x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L847)

<a id="rule-a26a0f85a329b"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_bf16n_tensor_op_f32 / 256x32x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_bf16_narrow_mma_n.cu#L919)

<a id="rule-c495b980f622e"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L126)

<a id="rule-d95dbd2ffd99f"></a> `SM100Only_Device_Gemm_e4m3t_e5m2n_void_f32t_tensor_op_f32 / 64x128x128_1x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L201)

<a id="rule-805fda93a61b4"></a> `SM100Only_Device_Gemm_e5m2n_e4m3n_void_f32t_tensor_op_f32 / 128x64x128_1x8x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L272)

<a id="rule-6a95c8f7a7a01"></a> `SM100Only_Device_Gemm_e5m2t_e5m2t_void_f32n_tensor_op_f32 / 128x128x128_2x8x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L347)

<a id="rule-5ab310959f926"></a> `SM100Only_Device_Gemm_e5m2n_e4m3t_void_f32n_tensor_op_f32 / 128x64x128_2x4x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L419)

<a id="rule-9adf1366a1f0d"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_f32n_tensor_op_f32 / 128x128x128_16x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L495)

<a id="rule-2bf2cd73d41d7"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L566)

<a id="rule-098adc8e6de65"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_void_f32n_tensor_op_f32 / 256x256x128_2x1x1_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L641)

<a id="rule-12c0ad25f15d9"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L126)

<a id="rule-950f4c16f98b8"></a> `SM100Only_Device_Gemm_e4m3t_e5m2n_void_f32t_tensor_op_f32 / 64x128x128_1x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L201)

<a id="rule-8364fbedbef02"></a> `SM100Only_Device_Gemm_e5m2n_e4m3n_void_f32t_tensor_op_f32 / 128x64x128_1x8x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L272)

<a id="rule-21bcdae9f662c"></a> `SM100Only_Device_Gemm_e5m2t_e5m2t_void_f32n_tensor_op_f32 / 128x128x128_2x8x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L347)

<a id="rule-39586e2e9214a"></a> `SM100Only_Device_Gemm_e5m2n_e4m3t_void_f32n_tensor_op_f32 / 128x64x128_2x4x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L419)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
