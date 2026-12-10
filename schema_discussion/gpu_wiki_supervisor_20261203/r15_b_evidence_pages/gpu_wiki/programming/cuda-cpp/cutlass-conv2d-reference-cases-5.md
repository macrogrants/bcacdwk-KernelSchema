# CUTLASS conv2d · 输入布局和输出哈希的匹配（5）

使用缓存时，必须同时匹配 operation、问题形状、步长/布局、dtype、输入与系数。输出摘要对应这种组合，在另一个架构拿到相同测试名并不能替代实际执行。以下只判断某个组合会使用哪类 oracle，原哈希仍在定版缓存。

<a id="case-97b7e5d01bf6"></a> `dgrad_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L946)

<a id="case-e2ea503550ac"></a> `dgrad_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L987)

<a id="case-f4ea23c831ee"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1029)

<a id="case-5e71d7d7f84e"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L818)

<a id="case-6e46ecf66882"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L859)

<a id="case-588922dc0d25"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L900)

<a id="case-ba5c21e63c09"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L943)

<a id="case-c36472cf0fa0"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L984)

<a id="case-d14e9cc9681a"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1028)

<a id="case-244253a07b03"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L817)

<a id="case-c1f76fdf00ef"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L858)

<a id="case-f08d48961400"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L899)

<a id="case-42ad36af73c5"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L942)

<a id="case-103b572fd5b5"></a> `dgrad_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L983)

<a id="case-77adefd74893"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1031)

<a id="case-360b68c8315b"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L820)

<a id="case-bea0ebc02dfb"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L861)

<a id="case-33dfc985bffb"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L902)

<a id="case-48dd9253c522"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L945)

<a id="case-147f5196f356"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L986)

<a id="case-fc250da5f79e"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1030)

<a id="case-adc78c1dfac2"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L819)

<a id="case-ba81172ddea4"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L860)

<a id="case-2d7d212ec7b1"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L901)

<a id="case-a745fa9ca522"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L944)

<a id="case-65ac13d8be24"></a> `dgrad_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L985)

<a id="case-cd7697651d68"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L182)

<a id="case-31aa3ceb7b03"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L379)

<a id="case-8171f5dbe2fc"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L103)

<a id="case-323a7c5a2e5a"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L105)

<a id="case-756f6c07d9db"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L112)

<a id="case-b28842e0dd40"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L160)

<a id="case-2bc37ff61c7c"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L208)

<a id="case-314ead27cb74"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L256)

<a id="case-3161b5ea2c81"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L113)

<a id="case-eec44ba0231b"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L105)

<a id="case-4404837bab67"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L181)

<a id="case-d42a91b8768e"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L378)

<a id="case-5ba97bed379c"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L102)

<a id="case-36d601e8715d"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L104)

<a id="case-45e5ebe18ebb"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L111)

<a id="case-7cf62d383dc8"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L159)

<a id="case-1ee804c2c8aa"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L207)

<a id="case-0f4c1b6ffca2"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L255)

<a id="case-c7b33f5725da"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L112)

<a id="case-ddf986e9f29d"></a> `dgrad_1x29x37x160_29x37_224x5x5_pad_h2w2_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L104)

<a id="case-0eea2cb4752e"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1039)

<a id="case-477c665714c8"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L828)

<a id="case-43649f73150c"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L869)

<a id="case-8c8a88da8f57"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L910)

<a id="case-47232d3e4ff9"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L953)

<a id="case-4b1364a9da09"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L994)

<a id="case-dee3e250a1a2"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1038)

<a id="case-eb7228663a7f"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L827)

<a id="case-5dd0b7579b18"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L868)

<a id="case-1dc8cc08b5ef"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L909)

<a id="case-4a69bd9fd3bf"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L952)

<a id="case-c0d85ebe6a5c"></a> `dgrad_1x32x32x16_6x16_32x3x3_pad_h1w1_stride_h6w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L993)

<a id="case-832db81db2e2"></a> `dgrad_1x4x4x12_1x1_8x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L913)

<a id="case-564212f09f32"></a> `dgrad_1x4x4x12_1x1_8x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L912)

<a id="case-c4a852942352"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1021)

<a id="case-4bdcd1a06415"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L810)

<a id="case-08e767a88d9f"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L851)

<a id="case-7b11038cb363"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L892)

<a id="case-ad7c3e2a349e"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L935)

<a id="case-18a8fb03cdef"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L976)

<a id="case-553082ab5e57"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1020)

<a id="case-2ade512e58fc"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L809)

<a id="case-e0c4aadc9e06"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L850)

<a id="case-99eb12f1a6b5"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L891)

<a id="case-6fa1375a6be7"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L934)

<a id="case-cd45458d7164"></a> `dgrad_1x55x51x256_28x26_512x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L975)

<a id="case-6bc1cdfa4b5b"></a> `dgrad_1x55x55x12_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L999)

<a id="case-c3180d9f103e"></a> `dgrad_1x55x55x12_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L998)

<a id="case-e16156b84ddb"></a> `dgrad_1x56x56x12_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L997)

<a id="case-e69cc5d2d9a5"></a> `dgrad_1x56x56x12_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L996)

<a id="case-7c0eec39f410"></a> `dgrad_1x56x56x8_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1040)

<a id="case-a0174cdaffd0"></a> `dgrad_1x56x56x8_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L829)

<a id="case-eddf2b36aeb8"></a> `dgrad_1x56x56x8_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L870)

<a id="case-1ff11344367c"></a> `dgrad_1x56x56x8_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L911)

<a id="case-4818d94b12fd"></a> `dgrad_1x56x56x8_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L954)

<a id="case-1808cf95d5f2"></a> `dgrad_1x56x56x8_28x28_8x1x1_pad_h0w0_stride_h2w2_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L995)

<a id="case-dfc050c83731"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1023)

<a id="case-045102119f0a"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L812)

<a id="case-7e303f62168c"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L853)

<a id="case-7b7dd1e59e29"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L894)

<a id="case-d3a362139e52"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L937)

<a id="case-0bc29bb222c8"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L978)

<a id="case-4619b80ea1d0"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L1022)

<a id="case-21652c465720"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L811)

<a id="case-2362916b8b65"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L852)

<a id="case-aa0850aeb789"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L893)

<a id="case-d05fe5701c18"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L936)

<a id="case-e4e9b9aca605"></a> `dgrad_1x71x80x32_36x40_64x5x5_pad_h2w2_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L977)

<a id="case-8b8e6fd1116e"></a> `dgrad_1x7x8x2_7x8_8x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L164)

<a id="case-f8f6c00eff8a"></a> `dgrad_1x7x8x2_7x8_8x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L163)

<a id="case-e8af3f83ac61"></a> `dgrad_1x7x8x4_7x8_8x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L361)

<a id="case-61aab16d219a"></a> `dgrad_1x7x8x4_7x8_8x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L87)

<a id="case-9193a157dd3f"></a> `dgrad_1x7x8x4_7x8_8x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L360)

<a id="case-4e0e3eb02919"></a> `dgrad_1x7x8x4_7x8_8x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L86)

[返回CUTLASS conv2d 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-da2278049)
