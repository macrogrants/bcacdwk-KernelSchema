# SM100 gemm · 验证的输入与具体预期

这些是原库的测试定义。静态检查、host 测试和设备执行日志分开解释；不把测试名所含参数当作实测。

<a id="check-6f0bc7a790b6a03"></a> **`cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_128x128x128_1x1x1_0_tnt_align16_1sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `6`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f32_void_f8_stage.cu#L212)

<a id="check-294a6b72d76fdbf"></a> **`cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_128x256x128_1x1x1_0_tnt_align16_1sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f32_void_f8_stage.cu#L218)

<a id="check-f1e7b0786edb792"></a> **`cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_256x128x128_2x1x1_0_tnt_align16_2sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `9`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f32_void_f8_stage.cu#L224)

<a id="check-b061649e4336186"></a> **`cutlass3x_sm100_tensorop_gemm_e4m3_e4m3_f32_void_e4m3_256x256x128_2x1x1_0_tnt_align16_2sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `6`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f8_f8_f32_void_f8_stage.cu#L230)

<a id="check-d83201c570f77b3"></a> **`cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_128x128x64_1x1x1_0_tnt_align8_1sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `6`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L211)

<a id="check-5d77297abb1d44a"></a> **`cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_128x256x64_1x1x1_0_tnt_align8_1sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L217)

<a id="check-fc24812a308f9c7"></a> **`cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_256x128x64_2x1x1_0_tnt_align8_2sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `8`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L223)

<a id="check-1055d42c9872e3b"></a> **`cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_256x256x64_2x1x1_0_tnt_align8_2sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `6`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L229)

<a id="check-109feb869b9c28b"></a> **`cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_128x128x32_1x1x1_0_tnt_align4_1sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `6`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f32_f32_f32_void_f32_stage.cu#L212)

<a id="check-e9104e49ee1b8e8"></a> **`cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_128x256x32_1x1x1_0_tnt_align4_1sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `4`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f32_f32_f32_void_f32_stage.cu#L218)

<a id="check-b84e36476d4dadc"></a> **`cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_256x128x32_2x1x1_0_tnt_align4_2sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `8`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f32_f32_f32_void_f32_stage.cu#L224)

<a id="check-21ad62101faccb2"></a> **`cutlass3x_sm100_tensorop_gemm_f32_f32_f32_void_f32_256x256x32_2x1x1_0_tnt_align4_2sm, stage_check`**。该测试的具体谓词为 `Stages` 必须等于 `6`。 [固定测试及预期](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f32_f32_f32_void_f32_stage.cu#L230)

[返回SM100 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
