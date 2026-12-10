# CUTLASS conv3d · 输入布局和输出哈希的匹配（2）

使用缓存时，必须同时匹配 operation、问题形状、步长/布局、dtype、输入与系数。输出摘要对应这种组合，在另一个架构拿到相同测试名并不能替代实际执行。以下只判断某个组合会使用哪类 oracle，原哈希仍在定版缓存。

<a id="case-20c235e0d8c2"></a> `fprop_1x8x8x8x128_88x8_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L229)

<a id="case-3784ad7b24bc"></a> `fprop_1x8x8x8x128_88x8_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L228)

<a id="case-11fe382755a3"></a> `fprop_1x8x8x8x32_66x6_32x3x3_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha2_beta2` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L236)

<a id="case-3b30c97f9eec"></a> `fprop_1x8x8x8x4_88x8_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L205)

<a id="case-6cbc3663baac"></a> `fprop_1x8x8x8x4_88x8_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L204)

<a id="case-908ddade6e56"></a> `fprop_1x8x8x8x64_44x4_128x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L225)

<a id="case-4b10df7ad72f"></a> `fprop_1x8x8x8x64_44x4_128x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L224)

<a id="case-43ba8b1d58c3"></a> `fprop_1x8x8x8x64_88x8_64x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L223)

<a id="case-8438738a8910"></a> `fprop_1x8x8x8x64_88x8_64x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L222)

<a id="case-9d65f4265c8d"></a> `wgrad_(1,1,8,8,16)_(1,1,8,8,128)_padl(0,0,0)_padu(0,0,0)_str(1,1,1)_dil(1,1,1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L20)

<a id="case-146e0fbbd00a"></a> `wgrad_(2,13,6,5,96)_(2,16,10,16,128)_padl(1,0,1)_padu(0,2,0)_str(1,1,1)_dil(2,2,3)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L23)

<a id="case-0ebfecdb0e22"></a> `wgrad_(2,3,4,6,96)_(2,3,5,8,128)_padl(1,1,1)_padu(1,1,1)_str(1,1,1)_dil(1,1,1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L21)

<a id="case-81f257383155"></a> `wgrad_(2,8,5,5,96)_(2,16,10,16,128)_padl(1,0,1)_padu(0,2,0)_str(2,2,3)_dil(1,1,1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L22)

<a id="case-408f258c54a8"></a> `wgrad_1x11x15x19x64_1215x20_32x3x6_pad_d1h1w3_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L451)

<a id="case-3698178f72df"></a> `wgrad_1x11x15x19x64_1215x20_32x3x6_pad_d1h1w3_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1056)

<a id="case-9340876bf147"></a> `wgrad_1x11x15x19x64_1215x20_32x3x6_pad_d1h1w3_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L289)

<a id="case-4aa00d9f8d90"></a> `wgrad_1x11x15x19x64_1215x20_32x3x6_pad_d1h1w3_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L450)

<a id="case-8c977b988586"></a> `wgrad_1x11x15x19x64_1215x20_32x3x6_pad_d1h1w3_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1055)

<a id="case-3f3eda30578e"></a> `wgrad_1x11x15x19x64_1215x20_32x3x6_pad_d1h1w3_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L288)

<a id="case-7a258e427a94"></a> `wgrad_1x16x16x16x32_1616x16_32x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L455)

<a id="case-91359d2e5a0e"></a> `wgrad_1x16x16x16x32_1616x16_32x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1060)

<a id="case-6f22cb55cee8"></a> `wgrad_1x16x16x16x32_1616x16_32x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L293)

<a id="case-6dd1cb516f4a"></a> `wgrad_1x16x16x16x32_1616x16_32x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L454)

<a id="case-cc1f34b85341"></a> `wgrad_1x16x16x16x32_1616x16_32x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1059)

<a id="case-82a55f6c3d87"></a> `wgrad_1x16x16x16x32_1616x16_32x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L292)

<a id="case-854b3e77a9c7"></a> `wgrad_1x16x16x16x32_88x8_128x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L471)

<a id="case-fdc5672d13ea"></a> `wgrad_1x16x16x16x32_88x8_128x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1076)

<a id="case-0d1858c1d7c1"></a> `wgrad_1x16x16x16x32_88x8_128x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L309)

<a id="case-fbddf929fffd"></a> `wgrad_1x16x16x16x32_88x8_128x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L470)

<a id="case-7585ea9d5ec3"></a> `wgrad_1x16x16x16x32_88x8_128x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1075)

<a id="case-2fb76f5d39d2"></a> `wgrad_1x16x16x16x32_88x8_128x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L308)

<a id="case-df9564cf44c1"></a> `wgrad_1x16x16x16x32_88x8_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L457)

<a id="case-043f975996f3"></a> `wgrad_1x16x16x16x32_88x8_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1062)

<a id="case-1a9014befaf7"></a> `wgrad_1x16x16x16x32_88x8_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L295)

<a id="case-eb1c2f958ecd"></a> `wgrad_1x16x16x16x32_88x8_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L456)

<a id="case-b1e2f29b124b"></a> `wgrad_1x16x16x16x32_88x8_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1061)

<a id="case-464e4472b0c6"></a> `wgrad_1x16x16x16x32_88x8_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L294)

<a id="case-e18ffda07c13"></a> `wgrad_1x16x16x16x4_1616x16_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L281)

<a id="case-72bae45c6c9c"></a> `wgrad_1x16x16x16x4_1616x16_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L280)

<a id="case-9e0a85b6cf26"></a> `wgrad_1x16x16x16x64_1616x16_64x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L467)

<a id="case-91f3cfefa6ce"></a> `wgrad_1x16x16x16x64_1616x16_64x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1072)

<a id="case-e60b566abaa0"></a> `wgrad_1x16x16x16x64_1616x16_64x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L305)

<a id="case-a7876eb80b3f"></a> `wgrad_1x16x16x16x64_1616x16_64x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L466)

<a id="case-02c896ba568e"></a> `wgrad_1x16x16x16x64_1616x16_64x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1071)

<a id="case-9a32a52bfe65"></a> `wgrad_1x16x16x16x64_1616x16_64x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L304)

<a id="case-34a4434621ce"></a> `wgrad_1x16x16x16x8_1616x16_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L443)

<a id="case-6a702841baf2"></a> `wgrad_1x16x16x16x8_1616x16_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1048)

<a id="case-8df3e4bd8183"></a> `wgrad_1x16x16x16x8_1616x16_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L442)

<a id="case-2ba159868267"></a> `wgrad_1x16x16x16x8_1616x16_8x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1047)

<a id="case-39b0a5e64567"></a> `wgrad_1x1x15x19x160_113x14_224x3x6_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L445)

<a id="case-7cbeaf6cdaae"></a> `wgrad_1x1x15x19x160_113x14_224x3x6_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1050)

<a id="case-3b7d4b5d1dec"></a> `wgrad_1x1x15x19x160_113x14_224x3x6_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L283)

<a id="case-24742d0b59b3"></a> `wgrad_1x1x15x19x160_113x14_224x3x6_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L444)

<a id="case-160d9c0fe778"></a> `wgrad_1x1x15x19x160_113x14_224x3x6_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1049)

<a id="case-b5208b1447d4"></a> `wgrad_1x1x15x19x160_113x14_224x3x6_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L282)

<a id="case-035fd8de5407"></a> `wgrad_1x1x1x8x4_33x8_8x1x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L277)

<a id="case-e6b45679a6c1"></a> `wgrad_1x1x1x8x4_33x8_8x1x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L276)

<a id="case-60fe1d37ca9f"></a> `wgrad_1x1x1x8x8_33x8_8x1x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L439)

<a id="case-59a8417f1989"></a> `wgrad_1x1x1x8x8_33x8_8x1x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1044)

<a id="case-5b0ec7e65e37"></a> `wgrad_1x1x1x8x8_33x8_8x1x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L438)

<a id="case-a0fa882ebc7d"></a> `wgrad_1x1x1x8x8_33x8_8x1x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1043)

<a id="case-ab174de4c6fd"></a> `wgrad_1x1x3x3x4_13x3_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L275)

<a id="case-e3143308cc6a"></a> `wgrad_1x1x3x3x4_13x3_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L274)

<a id="case-172005bac926"></a> `wgrad_1x1x3x3x8_13x3_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L437)

<a id="case-f80478ac0422"></a> `wgrad_1x1x3x3x8_13x3_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1042)

<a id="case-f25b98ff5949"></a> `wgrad_1x1x3x3x8_13x3_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L436)

<a id="case-cd0f710423a7"></a> `wgrad_1x1x3x3x8_13x3_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1041)

<a id="case-074cac1acdf7"></a> `wgrad_1x1x7x7x4_15x5_16x3x3_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L287)

<a id="case-5f1b494b66ac"></a> `wgrad_1x1x7x7x4_15x5_16x3x3_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L286)

<a id="case-72aab5c39b84"></a> `wgrad_1x1x7x7x8_15x5_16x3x3_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L449)

<a id="case-3f98ad8e9502"></a> `wgrad_1x1x7x7x8_15x5_16x3x3_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1054)

<a id="case-a9ee1ac36ec9"></a> `wgrad_1x1x7x7x8_15x5_16x3x3_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L448)

<a id="case-4fc7133e1769"></a> `wgrad_1x1x7x7x8_15x5_16x3x3_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1053)

<a id="case-916fde35792f"></a> `wgrad_1x2x1x1x4_11x1_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L285)

<a id="case-1ba5593fcb73"></a> `wgrad_1x2x1x1x4_11x1_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L284)

<a id="case-59c17f573e40"></a> `wgrad_1x2x1x1x8_11x1_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L447)

<a id="case-6e9c59203321"></a> `wgrad_1x2x1x1x8_11x1_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1052)

<a id="case-26ad7e383311"></a> `wgrad_1x2x1x1x8_11x1_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L446)

<a id="case-5cfcb516699b"></a> `wgrad_1x2x1x1x8_11x1_8x1x1_pad_d0h0w0_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1051)

<a id="case-eec3a5d86372"></a> `wgrad_1x32x32x32x16_1616x16_32x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L453)

<a id="case-d4fb3e33cdc8"></a> `wgrad_1x32x32x32x16_1616x16_32x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1058)

<a id="case-638f8b70a70c"></a> `wgrad_1x32x32x32x16_1616x16_32x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L291)

<a id="case-4285d70e3217"></a> `wgrad_1x32x32x32x16_1616x16_32x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L452)

<a id="case-b5cf27e16b26"></a> `wgrad_1x32x32x32x16_1616x16_32x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1057)

<a id="case-5cdbe934fa77"></a> `wgrad_1x32x32x32x16_1616x16_32x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L290)

<a id="case-f74f17eaa233"></a> `wgrad_1x32x32x32x16_1616x16_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L469)

<a id="case-86e017326cdb"></a> `wgrad_1x32x32x32x16_1616x16_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1074)

<a id="case-53e649ff5d2a"></a> `wgrad_1x32x32x32x16_1616x16_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L307)

<a id="case-89639505e399"></a> `wgrad_1x32x32x32x16_1616x16_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L468)

<a id="case-0f11c0247b37"></a> `wgrad_1x32x32x32x16_1616x16_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1073)

<a id="case-243d9f3eef19"></a> `wgrad_1x32x32x32x16_1616x16_64x2x2_pad_d0h0w0_stride_d2h2w2_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L306)

<a id="case-1fd44baf3224"></a> `wgrad_1x4x4x4x128_44x4_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L463)

<a id="case-56fa693bed48"></a> `wgrad_1x4x4x4x128_44x4_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1068)

<a id="case-01eac4f98c93"></a> `wgrad_1x4x4x4x128_44x4_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L301)

<a id="case-0d753177d574"></a> `wgrad_1x4x4x4x128_44x4_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L462)

<a id="case-a50312a4b822"></a> `wgrad_1x4x4x4x128_44x4_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1067)

<a id="case-c7dd281e1f7b"></a> `wgrad_1x4x4x4x128_44x4_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_corr_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L300)

<a id="case-f578ed2071d2"></a> `wgrad_1x8x8x8x128_88x8_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L465)

<a id="case-f6bb6cb446e8"></a> `wgrad_1x8x8x8x128_88x8_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `hndhwc_hndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1070)

<a id="case-07582a6beac1"></a> `wgrad_1x8x8x8x128_88x8_128x3x3_pad_d1h1w1_stride_d1h1w1_dil_d1h1w1_conv_alpha1_beta0` 采用 `tf32ndhwc_tf32ndhwc_fndhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L303)

[返回CUTLASS conv3d 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-da2278049)
