# SM100 · 输入与测试条件（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ae449d6ce9857"></a> `SM100Only_Device_Gemm_e4m3t_e4m3n_void_f32n_tensor_op_f32 / 128x128x128_16x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L495)

<a id="rule-3add7d005332d"></a> `SM100Only_Device_Gemm_e4m3n_e4m3n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L566)

<a id="rule-64bfbf3ba7b43"></a> `SM100Only_Device_Gemm_e4m3t_e4m3t_void_f32n_tensor_op_f32 / 256x256x128_2x1x1_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/f8_f8_void_f32.cu#L641)

<a id="rule-da401a127627e"></a> `SM100Only_Device_Gemm_e2m1n_e2m3n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L160)

<a id="rule-d69cf35d18f53"></a> `SM100Only_Device_Gemm_e3m2n_e2m1n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L231)

<a id="rule-903ce010c95eb"></a> `SM100Only_Device_Gemm_e2m1n_e2m1n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L306)

<a id="rule-8bbe145a7b699"></a> `SM100Only_Device_Gemm_e2m3n_e3m2n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L377)

<a id="rule-1c907a64a0f47"></a> `SM100Only_Device_Gemm_e3m2n_e3m2n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L452)

<a id="rule-c5b28825d3071"></a> `SM100Only_Device_Gemm_e2m1n_e2m1n_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L523)

<a id="rule-c3c53e94a3cd2"></a> `SM100Only_Device_Gemm_e2m1n_e2m3n_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L598)

<a id="rule-216138c8e5a73"></a> `SM100Only_Device_Gemm_e2m1n_e2m1n_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L669)

<a id="rule-d94144c338825"></a> `SM100Only_Device_Gemm_e2m1n_e2m3n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L160)

<a id="rule-ff9a6b3bf3c37"></a> `SM100Only_Device_Gemm_e3m2n_e2m1n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L231)

<a id="rule-b11aca61482a1"></a> `SM100Only_Device_Gemm_e2m1n_e2m1n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L306)

<a id="rule-9ec407f8c27c5"></a> `SM100Only_Device_Gemm_e2m3n_e3m2n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L377)

<a id="rule-dfe6f717c1ff7"></a> `SM100Only_Device_Gemm_e3m2n_e3m2n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L452)

<a id="rule-069e6b06d6d13"></a> `SM100Only_Device_Gemm_e2m1n_e2m1n_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L523)

<a id="rule-dfe0ae4481268"></a> `SM100Only_Device_Gemm_e2m1n_e2m3n_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L598)

<a id="rule-1bf3aa3882ac3"></a> `SM100Only_Device_Gemm_e2m1n_e2m1n_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nn_layout.cu#L669)

<a id="rule-658f49c5c39c6"></a> `SM100Only_Device_Gemm_e2m1n_e2m3t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L156)

<a id="rule-edecaf5cd2817"></a> `SM100Only_Device_Gemm_e2m1n_e2m1t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L231)

<a id="rule-f235d5a1ccf08"></a> `SM100Only_Device_Gemm_e3m2n_e2m1t_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L302)

<a id="rule-8bde74deedad7"></a> `SM100Only_Device_Gemm_e2m1n_e2m3t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L156)

<a id="rule-2d92725e60e07"></a> `SM100Only_Device_Gemm_e2m1n_e2m1t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L231)

<a id="rule-dee0b3a05babb"></a> `SM100Only_Device_Gemm_e3m2n_e2m1t_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_nt_layout.cu#L302)

<a id="rule-869e2b741782e"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L156)

<a id="rule-8d22b8f15e80c"></a> `SM100Only_Device_Gemm_e2m3t_e2m3n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L231)

<a id="rule-975812f82ba7c"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 64x192x128_2x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L302)

<a id="rule-539cd7ab14233"></a> `SM100Only_Device_Gemm_e3m2t_e3m2n_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L373)

<a id="rule-14ee6db7f533e"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L448)

<a id="rule-a56151f9c78db"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L519)

<a id="rule-51481bf4c6004"></a> `SM100Only_Device_Gemm_e2m3t_e3m2n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L594)

<a id="rule-66836ace7b521"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L665)

<a id="rule-0afa411641249"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L740)

<a id="rule-f433e5f20a066"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L811)

<a id="rule-cadb7c276c62f"></a> `SM100Only_Device_Gemm_e2m3t_e2m1n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L886)

<a id="rule-e50e055bf8eaa"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L957)

<a id="rule-68c22f473ad97"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L1032)

<a id="rule-5e2667f169923"></a> `SM100Only_Device_Gemm_e2m1t_e3m2n_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L1103)

<a id="rule-3b7468d2bd43b"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L1178)

<a id="rule-744cac637294f"></a> `SM100Only_Device_Gemm_e2m3t_e3m2n_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L1249)

<a id="rule-38471a3151227"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L156)

<a id="rule-e53c01689a946"></a> `SM100Only_Device_Gemm_e2m3t_e2m3n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L231)

<a id="rule-b379277a6888e"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 64x192x128_2x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L302)

<a id="rule-738fab76f756f"></a> `SM100Only_Device_Gemm_e3m2t_e3m2n_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L373)

<a id="rule-c3049478c7657"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L448)

<a id="rule-a654002e8b350"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L519)

<a id="rule-1bfa51b1a3c89"></a> `SM100Only_Device_Gemm_e2m3t_e3m2n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L594)

<a id="rule-c825aa8264911"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L665)

<a id="rule-bbefbd19f9d62"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L740)

<a id="rule-47bc354e559a5"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L811)

<a id="rule-7af14d4afd85a"></a> `SM100Only_Device_Gemm_e2m3t_e2m1n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L886)

<a id="rule-9dcc9407b8f44"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L957)

<a id="rule-e4ca7fffe1144"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L1032)

<a id="rule-5419a72671748"></a> `SM100Only_Device_Gemm_e2m1t_e3m2n_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L1103)

<a id="rule-c820e4951102d"></a> `SM100Only_Device_Gemm_e2m1t_e2m1n_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L1178)

<a id="rule-5bf1f42feeedc"></a> `SM100Only_Device_Gemm_e2m3t_e3m2n_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tn_layout.cu#L1249)

<a id="rule-609e8f6bcb5e9"></a> `SM100Only_Device_Gemm_e2m1t_e2m1t_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L159)

<a id="rule-1f6f32237c68e"></a> `SM100Only_Device_Gemm_e2m3t_e2m3t_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L230)

<a id="rule-3fb6ad08d931c"></a> `SM100Only_Device_Gemm_e2m1t_e2m1t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L305)

<a id="rule-88953ff07b08c"></a> `SM100Only_Device_Gemm_e3m2t_e3m2t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L376)

<a id="rule-193a06b645957"></a> `SM100Only_Device_Gemm_e2m1t_e2m1t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L451)

<a id="rule-194f0408297d7"></a> `SM100Only_Device_Gemm_e2m1t_e2m3t_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L522)

<a id="rule-20a807611498c"></a> `SM100Only_Device_Gemm_e2m1t_e2m1t_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L159)

<a id="rule-b532d9e9e8158"></a> `SM100Only_Device_Gemm_e2m3t_e2m3t_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L230)

<a id="rule-b7cc0eee4bf89"></a> `SM100Only_Device_Gemm_e2m1t_e2m1t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L305)

<a id="rule-f59b5c380571d"></a> `SM100Only_Device_Gemm_e3m2t_e3m2t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L376)

<a id="rule-f8a921ea42498"></a> `SM100Only_Device_Gemm_e2m1t_e2m1t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L451)

<a id="rule-d95921a6598d2"></a> `SM100Only_Device_Gemm_e2m1t_e2m3t_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f6f4_void_f32_tt_layout.cu#L522)

<a id="rule-d08f205698c98"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L159)

<a id="rule-4e91c7f1bbae3"></a> `SM100Only_Device_Gemm_e2m3n_e5m2t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L230)

<a id="rule-74a68f1d60536"></a> `SM100Only_Device_Gemm_e2m3n_e4m3t_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L305)

<a id="rule-e5cb70c8f9518"></a> `SM100Only_Device_Gemm_e3m2n_e5m2t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L376)

<a id="rule-49c5a97d0d166"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L451)

<a id="rule-0c8137c8e738f"></a> `SM100Only_Device_Gemm_e2m1n_e5m2t_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L522)

<a id="rule-8bad69a2eac87"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L597)

<a id="rule-4b19eff92d948"></a> `SM100Only_Device_Gemm_e2m3n_e4m3t_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L668)

<a id="rule-05df0c990f7df"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L159)

<a id="rule-7d75e064d8210"></a> `SM100Only_Device_Gemm_e2m3n_e5m2t_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L230)

<a id="rule-2d51753d84e39"></a> `SM100Only_Device_Gemm_e2m3n_e4m3t_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L305)

<a id="rule-84fcb91f41d82"></a> `SM100Only_Device_Gemm_e3m2n_e5m2t_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L376)

<a id="rule-53d9a051bae40"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L451)

<a id="rule-ead8c74c9606a"></a> `SM100Only_Device_Gemm_e2m1n_e5m2t_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L522)

<a id="rule-50d933ef9b60e"></a> `SM100Only_Device_Gemm_e2m1n_e4m3t_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L597)

<a id="rule-1118a4af44ea5"></a> `SM100Only_Device_Gemm_e2m3n_e4m3t_void_f32n_tensor_op_f32 / 256x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_nt_layout.cu#L668)

<a id="rule-0d4529edaabd4"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32 / 64x64x128_4x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L156)

<a id="rule-ab2e4844f8d4e"></a> `SM100Only_Device_Gemm_e2m3t_e5m2n_void_f32n_tensor_op_f32 / 64x128x128_2x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L231)

<a id="rule-b60a35a97672b"></a> `SM100Only_Device_Gemm_e3m2t_e4m3n_void_f32n_tensor_op_f32 / 64x192x128_2x4x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L303)

<a id="rule-acdcc618b61d1"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 64x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L374)

<a id="rule-54d09717f73ea"></a> `SM100Only_Device_Gemm_e3m2t_e4m3n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L449)

<a id="rule-2a6279962d09a"></a> `SM100Only_Device_Gemm_e2m3t_e5m2n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L520)

<a id="rule-748160aafefcf"></a> `SM100Only_Device_Gemm_e2m3t_e4m3n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_1sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L595)

<a id="rule-07ba3aba6ab5d"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_1sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L666)

<a id="rule-4166d416147c7"></a> `SM100Only_Device_Gemm_e2m3t_e4m3n_void_f32n_tensor_op_f32 / 128x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L741)

<a id="rule-4b552ec17c12d"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 128x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L812)

<a id="rule-be88c7c9f559a"></a> `SM100Only_Device_Gemm_e2m1t_e5m2n_void_f32n_tensor_op_f32 / 128x192x128_2x4x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L883)

<a id="rule-e89dabee4869c"></a> `SM100Only_Device_Gemm_e3m2t_e5m2n_void_f32n_tensor_op_f32 / 128x256x128_2x2x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L954)

<a id="rule-c688b64b9c4b3"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32 / 256x64x128_4x1x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L1029)

<a id="rule-9c7b25c00733f"></a> `SM100Only_Device_Gemm_e3m2t_e5m2n_void_f32n_tensor_op_f32 / 256x128x128_2x1x1_2sm`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L1100)

<a id="rule-fa15983747c53"></a> `SM100Only_Device_Gemm_e2m1t_e4m3n_void_f32n_tensor_op_f32 / 256x192x128_2x4x1_2sm_streamK`。测试要求 `pass` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/narrow_precision/f6f4_f8_void_f32_tn_layout.cu#L1175)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
