# SM100 · 输入与测试条件（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-203d565e2aaca"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L1246)

<a id="rule-9e219925d3eee"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L156)

<a id="rule-d79d112c5bf83"></a> `SM100Only_Device_Gemm_e2m3t_e5m2n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L231)

<a id="rule-ff5a269559126"></a> `SM100Only_Device_Gemm_e3m2t_e4m3n_void_f32n_tensor_op_f32 / 64x192x128_2x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L303)

<a id="rule-97d3a19657569"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L374)

<a id="rule-b4ddf4885c497"></a> `SM100Only_Device_Gemm_e3m2t_e4m3n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L449)

<a id="rule-2dbed71e7bf15"></a> `SM100Only_Device_Gemm_e2m3t_e5m2n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L520)

<a id="rule-596c5d133bd85"></a> `SM100Only_Device_Gemm_e2m3t_e4m3n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L595)

<a id="rule-984f5389432b2"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L666)

<a id="rule-9003b5603d712"></a> `SM100Only_Device_Gemm_e2m3t_e4m3n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L741)

<a id="rule-994d082f5e705"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L812)

<a id="rule-a7cae7b86521a"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L883)

<a id="rule-864a9e4185025"></a> `SM100Only_Device_Gemm_e3m2t_e5m2n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L954)

<a id="rule-0f125f500b17f"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L1029)

<a id="rule-30449ad232c83"></a> `SM100Only_Device_Gemm_e3m2t_e5m2n_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L1100)

<a id="rule-96dcc960ec583"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L1175)

<a id="rule-dbe8296d79716"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L1246)

<a id="rule-46c550dd28e9e"></a> `SM100Only_Device_Gemm_e4m3n_e2m3t_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L159)

<a id="rule-b2ad36e02ae13"></a> `SM100Only_Device_Gemm_e5m2n_e3m2t_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L230)

<a id="rule-8d2c3ade5b555"></a> `SM100Only_Device_Gemm_e4m3n_e2m1t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L305)

<a id="rule-6d5e67f586b96"></a> `SM100Only_Device_Gemm_e5m2n_e2m3t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L376)

<a id="rule-5c209b0c29f38"></a> `SM100Only_Device_Gemm_e4m3n_e3m2t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L451)

<a id="rule-9720a949edc37"></a> `SM100Only_Device_Gemm_e5m2n_e2m1t_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L522)

<a id="rule-02a30779a1a5d"></a> `SM100Only_Device_Gemm_e4m3n_e2m3t_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L159)

<a id="rule-3e55237928c6c"></a> `SM100Only_Device_Gemm_e5m2n_e3m2t_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L230)

<a id="rule-39b48b14adcad"></a> `SM100Only_Device_Gemm_e4m3n_e2m1t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L305)

<a id="rule-f6e7af8234aa3"></a> `SM100Only_Device_Gemm_e5m2n_e2m3t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L376)

<a id="rule-3a177b5e507ce"></a> `SM100Only_Device_Gemm_e4m3n_e3m2t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L451)

<a id="rule-b15c92c6f67e5"></a> `SM100Only_Device_Gemm_e5m2n_e2m1t_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_nt_layout.cu#L522)

<a id="rule-87d0eeb7349db"></a> `SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L160)

<a id="rule-d20084304de4f"></a> `SM100Only_Device_Gemm_e5m2t_e2m3n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L231)

<a id="rule-115d8e938d3ac"></a> `SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32 / 64x192x128_2x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L302)

<a id="rule-ad82f12f1d2b0"></a> `SM100Only_Device_Gemm_e4m3t_e3m2n_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L377)

<a id="rule-e25043358d207"></a> `SM100Only_Device_Gemm_e5m2t_e2m1n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L448)

<a id="rule-cdba756bd82d2"></a> `SM100Only_Device_Gemm_e4m3t_e2m3n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L523)

<a id="rule-7435a392e03fc"></a> `SM100Only_Device_Gemm_e5m2t_e3m2n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L594)

<a id="rule-8a39256d8f5aa"></a> `SM100Only_Device_Gemm_e4m3t_e2m3n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L669)

<a id="rule-e3200959b5593"></a> `SM100Only_Device_Gemm_e4m3t_e3m2n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L740)

<a id="rule-b8cdff0dfb5a5"></a> `SM100Only_Device_Gemm_e5m2t_e2m3n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L815)

<a id="rule-7c9cc7c3dc0a8"></a> `SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L886)

<a id="rule-844dc5937e90b"></a> `SM100Only_Device_Gemm_e4m3t_e3m2n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L961)

<a id="rule-e5dfbcbf85eff"></a> `SM100Only_Device_Gemm_e5m2t_e2m1n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L1032)

<a id="rule-e40f9d7d4b730"></a> `SM100Only_Device_Gemm_e5m2t_e2m1n_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L1103)

<a id="rule-080e27e841644"></a> `SM100Only_Device_Gemm_e4m3t_e2m3n_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L1174)

<a id="rule-905343fb1049b"></a> `SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L1249)

<a id="rule-bd7da575ee0cb"></a> `SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L160)

<a id="rule-2e8b60a4a4982"></a> `SM100Only_Device_Gemm_e5m2t_e2m3n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L231)

<a id="rule-ab327e5ef4a57"></a> `SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32 / 64x192x128_2x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L302)

<a id="rule-c19c54736d778"></a> `SM100Only_Device_Gemm_e4m3t_e3m2n_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L377)

<a id="rule-7e8c9b20a44a5"></a> `SM100Only_Device_Gemm_e5m2t_e2m1n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L448)

<a id="rule-989232700ecdf"></a> `SM100Only_Device_Gemm_e4m3t_e2m3n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L523)

<a id="rule-2c8c75a755da2"></a> `SM100Only_Device_Gemm_e5m2t_e3m2n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L594)

<a id="rule-fd2e3492ff016"></a> `SM100Only_Device_Gemm_e4m3t_e2m3n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L669)

<a id="rule-fa4d540e86a8a"></a> `SM100Only_Device_Gemm_e4m3t_e3m2n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L740)

<a id="rule-fae2ea45af758"></a> `SM100Only_Device_Gemm_e5m2t_e2m3n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L815)

<a id="rule-20b52a6fbd950"></a> `SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L886)

<a id="rule-b349b41002087"></a> `SM100Only_Device_Gemm_e4m3t_e3m2n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L961)

<a id="rule-de06c04cfcd96"></a> `SM100Only_Device_Gemm_e5m2t_e2m1n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L1032)

<a id="rule-36548c56be31c"></a> `SM100Only_Device_Gemm_e5m2t_e2m1n_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L1103)

<a id="rule-886253050107b"></a> `SM100Only_Device_Gemm_e4m3t_e2m3n_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L1174)

<a id="rule-0f26936864da9"></a> `SM100Only_Device_Gemm_e4m3t_e2m1n_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f8_f6f4_void_f32_tn_layout.cu#L1249)

<a id="rule-448444db2cb3d"></a> `SM100Only_Device_Gemm_s8t_s8n_s32t_s32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_rowscale_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L137)

<a id="rule-92ac803496b0d"></a> `SM100Only_Device_Gemm_s8t_s8n_s32t_s32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_colscale_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L219)

<a id="rule-95f2924929f19"></a> `SM100Only_Device_Gemm_s8t_s8n_s32t_s32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_rowscale_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L137)

<a id="rule-7ae47c78b7bf6"></a> `SM100Only_Device_Gemm_s8t_s8n_s32t_s32t_tensor_op_f32 / 128x128x128_1x2x1_1sm_colscale_bias_relu`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_s32_s32_fusion.cu#L219)

<a id="rule-d1748391e7799"></a> `SM100Only_Device_Gemm_s8n_s8t_void_s32n_tensor_op_f32 / 64x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L130)

<a id="rule-eeb5799933294"></a> `SM100Only_Device_Gemm_s8t_s8n_void_s32t_tensor_op_f32 / 64x128x128_1x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L201)

<a id="rule-0b2cbcfa893e4"></a> `SM100Only_Device_Gemm_s8n_s8n_void_s32t_tensor_op_f32 / 128x64x128_1x8x1_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L276)

<a id="rule-95d9a6b8da727"></a> `SM100Only_Device_Gemm_s8t_s8t_void_s32n_tensor_op_f32 / 128x128x128_2x8x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L347)

<a id="rule-11608dd919442"></a> `SM100Only_Device_Gemm_s8n_s8t_void_s32n_tensor_op_f32 / 128x64x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L423)

<a id="rule-67a35acf762b9"></a> `SM100Only_Device_Gemm_s8t_s8n_void_s32n_tensor_op_f32 / 128x128x128_16x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L495)

<a id="rule-9f16e914b01cf"></a> `SM100Only_Device_Gemm_s8n_s8n_void_s32n_tensor_op_f32 / 256x64x128_4x1x1_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L570)

<a id="rule-d7ca06b791da3"></a> `SM100Only_Device_Gemm_s8t_s8t_void_s32n_tensor_op_f32 / 256x256x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L641)

<a id="rule-2c43b6c0c5009"></a> `SM100Only_Device_Gemm_s8n_s8t_void_s32n_tensor_op_f32 / 64x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L130)

<a id="rule-6fc70a115b58b"></a> `SM100Only_Device_Gemm_s8t_s8n_void_s32t_tensor_op_f32 / 64x128x128_1x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L201)

<a id="rule-0efdbd4d95faf"></a> `SM100Only_Device_Gemm_s8n_s8n_void_s32t_tensor_op_f32 / 128x64x128_1x8x1_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L276)

<a id="rule-6cecfd8dd2703"></a> `SM100Only_Device_Gemm_s8t_s8t_void_s32n_tensor_op_f32 / 128x128x128_2x8x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L347)

<a id="rule-00d1fa0b5130c"></a> `SM100Only_Device_Gemm_s8n_s8t_void_s32n_tensor_op_f32 / 128x64x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L423)

<a id="rule-2cf725fe30e93"></a> `SM100Only_Device_Gemm_s8t_s8n_void_s32n_tensor_op_f32 / 128x128x128_16x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L495)

<a id="rule-aadd63cd2493c"></a> `SM100Only_Device_Gemm_s8n_s8n_void_s32n_tensor_op_f32 / 256x64x128_4x1x1_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L570)

<a id="rule-74284bb373417"></a> `SM100Only_Device_Gemm_s8t_s8t_void_s32n_tensor_op_f32 / 256x256x128_2x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/s8_s8_void_s32.cu#L641)

<a id="rule-972eb1bf8b498"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_2sm_f32_ptr_array / 256x128x64_4x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L117)

<a id="rule-f8baa009138dd"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L175)

<a id="rule-387acca0f1fed"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L233)

<a id="rule-509938a9efd35"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L291)

<a id="rule-da1bcc3c6f273"></a> `SM100_Device_Gemm_bf16t_bf16n_f32n_tensor_op_2sm_f32_ptr_array / 256x256x64_4x4x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L346)

<a id="rule-f83fc1bf89cc6"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_2sm_f32_ptr_array / 256x128x64_4x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L117)

<a id="rule-7de8c055982ac"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_1sm_f32_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L175)

<a id="rule-7afca8ae9e0db"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_1sm_f32_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L233)

<a id="rule-7bcd6481a4ef5"></a> `SM100_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_2sm_f32_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L291)

<a id="rule-61831e2f98916"></a> `SM100_Device_Gemm_bf16t_bf16n_f32n_tensor_op_2sm_f32_ptr_array / 256x256x64_4x4x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_bf16_bf16_bf16_tensor_op_f32_ptr_array.cu#L346)

<a id="rule-1530de655ac32"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_1sm_f16_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L117)

<a id="rule-861bf28231ca3"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_1sm_f16_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L175)

<a id="rule-cd7610bd2ce6b"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_1sm_f16_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L233)

<a id="rule-668fedbf01488"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_2sm_f16_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L291)

<a id="rule-23f117e471ccb"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_2sm_f16_ptr_array / 256x256x64_2x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L346)

<a id="rule-2be8f1b581397"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_1sm_f16_ptr_array / 64x128x64_1x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L117)

<a id="rule-b5a315b4aa9ed"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_1sm_f16_ptr_array / 128x128x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L175)

<a id="rule-52f8a1793dc4b"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_1sm_f16_ptr_array / 128x64x64_1x2x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L233)

<a id="rule-2d8195653a539"></a> `SM100_Device_Gemm_f16t_f16t_f16n_f16n_tensor_op_2sm_f16_ptr_array / 256x128x64_2x1x1`。测试要求 `result` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f16_f16_f16_tensor_op_f16_ptr_array.cu#L291)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
