# SM100 · 输入与测试条件（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-90a3e4a7aaa8a"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_ptr_array / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L110)

<a id="rule-80e050ddc391e"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_ptr_array / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L157)

<a id="rule-63219e9c8ec9f"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_ptr_array / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L204)

<a id="rule-d2c90fa3cd4e7"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_ptr_array / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L251)

<a id="rule-d9317073b0b3b"></a> `SM100_Device_Gemm_e4m3n_e4m3t_e4m3n_tensorop_1sm_f32_ptr_array / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L298)

<a id="rule-9b564892002f6"></a> `SM100_Device_Gemm_e4m3n_e4m3n_e4m3n_tensorop_1sm_f32_ptr_array / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L345)

<a id="rule-84ce155b0ffb5"></a> `SM100_Device_Gemm_e4m3t_e4m3t_e4m3n_tensorop_2sm_f32_ptr_array / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L392)

<a id="rule-75e1e8f3c1209"></a> `SM100_Device_Gemm_e4m3t_e4m3t_e4m3t_tensorop_2sm_f32_ptr_array / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_ptr_array.cu#L439)

<a id="rule-fc841df2823ca"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align8 / 64x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L95)

<a id="rule-d27dee1313b81"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align8 / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L133)

<a id="rule-6deeacac72366"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align4 / 64x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L171)

<a id="rule-8e5923d6812e0"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align4 / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L209)

<a id="rule-ab8b292fb26aa"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align8 / 64x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L95)

<a id="rule-095ea5fc56339"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align8 / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L133)

<a id="rule-6e07181028b9e"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align4 / 64x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L171)

<a id="rule-842422248c8bc"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype_align4 / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype_alignx.cu#L209)

<a id="rule-3ad249882d171"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 128x64x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L108)

<a id="rule-2235340a1376e"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 512x128x128_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L159)

<a id="rule-f1db3fc13640b"></a> `SM100_Device_Gemm_s8t_s8n_s32n_tensorop_1cta_s32_ptr_array / 64x256x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L211)

<a id="rule-5418eaf2f51e0"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_2cta_s32_ptr_array / 128x1024x128_2x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L263)

<a id="rule-87c78cb3b0523"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 128x64x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L108)

<a id="rule-9ed4ebdbe5a91"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 512x128x128_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L159)

<a id="rule-63c2838dbfbca"></a> `SM100_Device_Gemm_s8t_s8n_s32n_tensorop_1cta_s32_ptr_array / 64x256x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L211)

<a id="rule-0e9f000eee579"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_2cta_s32_ptr_array / 128x1024x128_2x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L263)

<a id="rule-b06f4c739af7a"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 128x64x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L108)

<a id="rule-5b8d2c2994bbf"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_1cta_s32_ptr_array / 512x128x128_4x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L159)

<a id="rule-f85cd505a9c04"></a> `SM100_Device_Gemm_s8t_s8n_s32n_tensorop_1cta_s32_ptr_array / 64x256x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L211)

<a id="rule-0badd660565dc"></a> `SM100_Device_Gemm_s8t_s8n_s8n_tensorop_2cta_s32_ptr_array / 128x1024x128_2x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_i8_i8_i8_tensor_op_s32_ptr_array.cu#L263)

<a id="rule-8c3f318cc5dca"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L115)

<a id="rule-7cc717bd18eb8"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L171)

<a id="rule-74a287d6f1ad3"></a> `SM100Only_Device_Gemm_e2m1t_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L227)

<a id="rule-87423b211958d"></a> `SM100Only_Device_Gemm_e2m1n_e4m3n_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L283)

<a id="rule-bc52c3b7cbfa3"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L115)

<a id="rule-b85c42a11261e"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L171)

<a id="rule-7cd89abd1ad1c"></a> `SM100Only_Device_Gemm_e2m1t_e4m3t_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L227)

<a id="rule-910d7820d30f4"></a> `SM100Only_Device_Gemm_e2m1n_e4m3n_e4m3t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf4_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L283)

<a id="rule-4dccd463b0b6e"></a> `SM100_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L112)

<a id="rule-79a717cc61a2a"></a> `SM100_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_auto / 512x256x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L165)

<a id="rule-4a84d68139151"></a> `SM100_Device_Gemm_e4m3n_e4m3t_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L219)

<a id="rule-e7dc29148087e"></a> `SM100_Device_Gemm_e4m3t_e4m3t_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L272)

<a id="rule-8f07726954776"></a> `SM100_Device_Gemm_e4m3n_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L325)

<a id="rule-76ec3919979eb"></a> `SM100_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L112)

<a id="rule-92ec6db62a233"></a> `SM100_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_auto / 512x256x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L165)

<a id="rule-c65276fb063b8"></a> `SM100_Device_Gemm_e4m3n_e4m3t_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L219)

<a id="rule-05abd948097aa"></a> `SM100_Device_Gemm_e4m3t_e4m3t_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L272)

<a id="rule-43dd923c9be5a"></a> `SM100_Device_Gemm_e4m3n_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L325)

<a id="rule-b2538ea3bd88c"></a> `SM100_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L112)

<a id="rule-86d8b12ffcfd9"></a> `SM100_Device_Gemm_e4m3n_e4m3t_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L165)

<a id="rule-81b7787d3bd6c"></a> `SM100_Device_Gemm_e4m3t_e4m3t_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L218)

<a id="rule-6b89088dff0ae"></a> `SM100_Device_Gemm_e4m3n_e4m3n_f32t_tensorop_2sm_f32_auto / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_auto.cu#L271)

<a id="rule-061890571e422"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L115)

<a id="rule-a8232422c7e2c"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L171)

<a id="rule-157a34f88e20a"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L227)

<a id="rule-dc9a3c92fe7b2"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L283)

<a id="rule-7ef654558ba5a"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L115)

<a id="rule-3d452501dc8ac"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L171)

<a id="rule-434fea3056839"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L227)

<a id="rule-12c58990e5d00"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_f32t_tensorop_2sm_f32_group / 512x256x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L283)

<a id="rule-0456809b89810"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L339)

<a id="rule-4ada338f846cd"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L115)

<a id="rule-0e2ca91111d7a"></a> `SM100Only_Device_Gemm_e4m3n_e4m3t_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L171)

<a id="rule-216cdffae525b"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L227)

<a id="rule-f8e567e0e7602"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_f32t_tensorop_2sm_f32_group / 512x256x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L283)

<a id="rule-048e9ba3615c6"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_f32t_tensorop_2sm_f32_group / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_mxf8_mxf8_mxf8_tensor_op_f32_group_gemm.cu#L339)

<a id="rule-a68762da34d88"></a> `SM100_Device_Gemm_f16t_f16n_f32t_tensorop_2sm_f32 / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_bf16_bf16_f32_tensor_op_f32.cu#L108)

<a id="rule-9c6fdf2b7f6c1"></a> `SM100_Device_Gemm_f16n_f16t_f32t_tensorop_2sm_f32 / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_bf16_bf16_f32_tensor_op_f32.cu#L160)

<a id="rule-8a8ac1862506a"></a> `SM100_Device_Gemm_f16t_f16t_f32t_tensorop_2sm_f32 / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_bf16_bf16_f32_tensor_op_f32.cu#L212)

<a id="rule-b9fc629867806"></a> `SM100_Device_Gemm_f16n_f16n_f32t_tensorop_2sm_f32 / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_bf16_bf16_f32_tensor_op_f32.cu#L264)

<a id="rule-2dcdb709d6ab8"></a> `SM100_Device_Gemm_bf16t_bf16t_bf32_void_f32n_tensor_op / 128x256x64_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_bf16_bf16_f32_tensor_op_f32.cu#L307)

<a id="rule-9efcaa8041160"></a> `SM100_Device_Gemm_f16t_f16n_f16t_tensorop_1cta_f32_bias_relu_aux / 128x256x64_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f16_tensor_op_f32_swap_ab_bias_relu.cu#L112)

<a id="rule-81ffea90b5bde"></a> `SM100_Device_Gemm_f16t_f16n_f16t_tensorop_2cta_f32_bias_gelu_aux / 128x1024x64_2x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f16_tensor_op_f32_swap_ab_bias_relu.cu#L165)

<a id="rule-14c5c95e5384c"></a> `SM100_Device_Gemm_f16t_f16t_f32_void_f16n_tensor_op / 128x256x64_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_tensor_op_f32.cu#L93)

<a id="rule-af249575713b3"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_runtime_datatype / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f4_f4_f32_tensor_op_f32_runtime_datatype.cu#L103)

<a id="rule-731e8863e5c82"></a> `SM100_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_runtime_datatype / 256x256x128_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f4_f4_f32_tensor_op_f32_runtime_datatype.cu#L151)

<a id="rule-d144ec723d54b"></a> `SM100_Device_Gemm_e3m2t_e2m3n_f32t_tensorop_1sm_f32_runtime_datatype / 256x256x128_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f6_f6_f32_tensor_op_f32_runtime_datatype.cu#L103)

<a id="rule-6c04c10a3e884"></a> `SM100_Device_Gemm_e3m2t_e2m3n_f32t_tensorop_1sm_f32_runtime_datatype / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f6_f6_f32_tensor_op_f32_runtime_datatype.cu#L150)

<a id="rule-d5cd1d7e8e44d"></a> `SM100_Device_Gemm_e4m3t_e2m1n_f32t_tensorop_2sm_f32_runtime_datatype / 256x128x128_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f4_f32_tensor_op_f32_runtime_datatype.cu#L103)

<a id="rule-3b4d487c81d35"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_gelu / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu.cu#L113)

<a id="rule-0abb4d2881b61"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_gelu / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu.cu#L164)

<a id="rule-12d290f14cd8a"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_bias_gelu / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu.cu#L215)

<a id="rule-e93755379c78b"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_bias_gelu / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu.cu#L266)

<a id="rule-3f9357cf74c8e"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_bias_dgelu / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu.cu#L317)

<a id="rule-45350550b7b62"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_relu_amax_aux / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L114)

<a id="rule-f2ffedf9b8252"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_colbias_relu_amax_aux / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L167)

<a id="rule-f303d7178537b"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_gelu_amax_aux / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L220)

<a id="rule-1d125988f4dd7"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_bias_gelu_amax_aux / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L273)

<a id="rule-e3e59bb574e65"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_bias_gelu_amax_aux / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_gelu_amax_aux.cu#L326)

<a id="rule-23ada9d87dee1"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_relu / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_relu.cu#L112)

<a id="rule-cee9a7cbc024f"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_relu_beta0 / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_relu.cu#L162)

<a id="rule-89745b5e651a1"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_colbias_relu / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_relu.cu#L213)

<a id="rule-b0ca70e15e751"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_relu / 64x128x128_1x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_relu.cu#L263)

<a id="rule-1b208f5646fa4"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_bias_relu / 256x128x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_relu.cu#L313)

<a id="rule-dc26dc56af960"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_2sm_f32_bias_relu / 512x512x128_4x4x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_bias_relu.cu#L363)

<a id="rule-3887a314c0c32"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_2sm_f32_runtime_datatype / 256x128x128_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype.cu#L103)

<a id="rule-9c253dbe711a1"></a> `SM100_Device_Gemm_e5m2t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype / 256x256x128_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype.cu#L150)

<a id="rule-800d3b1b474d7"></a> `SM100_Device_Gemm_e4m3t_e5m2n_e4m3t_tensorop_1sm_f32_runtime_datatype / 256x256x128_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype.cu#L197)

<a id="rule-d1a5978da3a99"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3t_tensorop_1sm_f32_runtime_datatype / 256x256x128_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype.cu#L244)

<a id="rule-d51c0985a4b1e"></a> `SM100_Device_Gemm_e5m2t_e5m2n_e5m2t_tensorop_2sm_f32_runtime_datatype / 256x256x128_2x2x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_f32_runtime_datatype.cu#L291)

<a id="rule-3ba56b1b931d7"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1cta_s32_batch_alpha_beta / 128x64x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_s32_batch_alpha_beta.cu#L116)

<a id="rule-d575303687193"></a> `SM100_Device_Gemm_e4m3t_e4m3n_e4m3n_tensorop_1sm_f32_bias_relu_batch_alpha_beta / 128x128x128_1x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f8_tensor_op_s32_batch_alpha_beta.cu#L166)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
