# CUTLASS conv2d · 输入布局和输出哈希的匹配（7）

使用缓存时，必须同时匹配 operation、问题形状、步长/布局、dtype、输入与系数。输出摘要对应这种组合，在另一个架构拿到相同测试名并不能替代实际执行。以下只判断某个组合会使用哪类 oracle，原哈希仍在定版缓存。

<a id="case-3fa52d847d0c"></a> `dgrad_3x7x9x4_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L367)

<a id="case-12437d397b71"></a> `dgrad_3x7x9x4_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L93)

<a id="case-95739bba6ae2"></a> `dgrad_3x7x9x4_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L366)

<a id="case-95a405759118"></a> `dgrad_3x7x9x4_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L92)

<a id="case-7c78fa6f218b"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L95)

<a id="case-3a7433f49da8"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L97)

<a id="case-3e15b18f1319"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L104)

<a id="case-d258b16b8a45"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L152)

<a id="case-ae4cbcf59e8f"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L200)

<a id="case-8d8cf131e8e9"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L248)

<a id="case-3395d29acac4"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L105)

<a id="case-0e39abc2eaa1"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L94)

<a id="case-dc34bd53f5c4"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L96)

<a id="case-06d600642ee3"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L103)

<a id="case-7de0d65c7b1c"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L151)

<a id="case-b39d99c13bc9"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L199)

<a id="case-c87d4396bd9e"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L247)

<a id="case-c91598cbb8be"></a> `dgrad_3x7x9x8_3x5_8x7x7_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L104)

<a id="case-feaeaf797d0f"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L93)

<a id="case-28cbd2cee523"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L95)

<a id="case-fa51fdec2a5d"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L102)

<a id="case-1fe8e08f2e59"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L150)

<a id="case-23ed6496086b"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L198)

<a id="case-5477627633e9"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L246)

<a id="case-7750cfc507e1"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L103)

<a id="case-f1988215dcba"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L92)

<a id="case-acc1ef8810c0"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L94)

<a id="case-aac97cf36605"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L101)

<a id="case-2834cd18dd76"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L149)

<a id="case-b5d0bde5b95d"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L197)

<a id="case-af646a067c1e"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L245)

<a id="case-94252bd5abed"></a> `dgrad_3x7x9x8_4x6_8x6x6_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L102)

<a id="case-d977152df0b4"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L91)

<a id="case-0f8534c1e520"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L93)

<a id="case-bb7900cd1c92"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L100)

<a id="case-243723adb811"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L148)

<a id="case-3ec817a501d0"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L196)

<a id="case-900c48e9a946"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L244)

<a id="case-c30be52216b0"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L101)

<a id="case-93d0b1ba9630"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L90)

<a id="case-f29ff9a4b579"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L92)

<a id="case-bb74cb94e48e"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L147)

<a id="case-b1ad28b29b21"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L195)

<a id="case-15ac63a9ac04"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L243)

<a id="case-bd5fb9d88aee"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L99)

<a id="case-ce0be461ca5b"></a> `dgrad_3x7x9x8_4x7_8x6x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L100)

<a id="case-51bd41717bcf"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L192)

<a id="case-3df0878528ff"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L389)

<a id="case-857d5e86b286"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L113)

<a id="case-deff97535c80"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L115)

<a id="case-5a5d1dccbf77"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L122)

<a id="case-be4eed207138"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L170)

<a id="case-e4df034e6361"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L218)

<a id="case-1deb29881ef1"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L266)

<a id="case-696adcb5d669"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L123)

<a id="case-8abf4dc5ea52"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L115)

<a id="case-95f886ef7091"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L191)

<a id="case-a8f4d9d9e5a3"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L388)

<a id="case-466e9d8d6323"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L112)

<a id="case-1791617ff649"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L114)

<a id="case-35fbfa296e79"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L121)

<a id="case-fc9e013eb663"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L169)

<a id="case-4b30e137771e"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L217)

<a id="case-dd0021be9c14"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L265)

<a id="case-37e8f9ca8463"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L122)

<a id="case-4579ba6dd9f2"></a> `dgrad_4x2x3x256_1x1_328x3x5_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L114)

<a id="case-6752a134618f"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L190)

<a id="case-dfbc35a4c75a"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L387)

<a id="case-12db5d2a2523"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L111)

<a id="case-522d51485712"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L113)

<a id="case-cb4c0359eaf9"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L120)

<a id="case-8372ee096bac"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L168)

<a id="case-20906883b681"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L216)

<a id="case-b38131df7754"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L264)

<a id="case-f8594b46c2c1"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L121)

<a id="case-23d6a9949e4e"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L113)

<a id="case-e5560bfb892a"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L189)

<a id="case-0d525b082e48"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L386)

<a id="case-ab8f907e70b8"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L110)

<a id="case-e896a26a8098"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L112)

<a id="case-4e59d4a20f00"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L119)

<a id="case-99406336eadb"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L167)

<a id="case-b7cee8311333"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L215)

<a id="case-4d496737d29d"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L263)

<a id="case-7fc4f6f8b676"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L120)

<a id="case-5ecc76cf3b5f"></a> `dgrad_4x4x5x128_3x3_256x3x6_pad_h0w0_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L112)

<a id="case-21cdfb0d2a6f"></a> `fprop_(1,8,8,64)_(16,1,1,64)_padl(0,0)_padu(0,0)_str(1,1)_dil(1,1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L69)

<a id="case-c6408ec5d689"></a> `fprop_(1,8,8,64)_(16,1,1,64)_padl(0,0)_padu(0,0)_str(1,1)_dil(1,1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L40)

<a id="case-3b611110e4e2"></a> `fprop_(1,8,8,64)_(16,1,1,64)_padl(0,0)_padu(0,0)_str(1,1)_dil(1,1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L11)

<a id="case-0f73ec416fb0"></a> `fprop_(1,8,8,64)_(64,1,1,64)_padl(0,0)_padu(0,0)_str(1,1)_dil(1,1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L68)

<a id="case-9ffff8e9ae0d"></a> `fprop_(1,8,8,64)_(64,1,1,64)_padl(0,0)_padu(0,0)_str(1,1)_dil(1,1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L39)

<a id="case-81003059cdd1"></a> `fprop_(1,8,8,64)_(64,1,1,64)_padl(0,0)_padu(0,0)_str(1,1)_dil(1,1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L10)

<a id="case-8085a532dd85"></a> `fprop_(2,16,16,64)_(256,2,5,64)_padl(1,1)_padu(0,0)_str(1,1)_dil(2,3)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L76)

<a id="case-835be3ebb3bd"></a> `fprop_(2,16,16,64)_(256,2,5,64)_padl(1,1)_padu(0,0)_str(1,1)_dil(2,3)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L47)

<a id="case-b9244655222a"></a> `fprop_(2,16,16,64)_(256,2,5,64)_padl(1,1)_padu(0,0)_str(1,1)_dil(2,3)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L18)

<a id="case-e46a08baef2c"></a> `fprop_(2,16,16,64)_(256,2,5,64)_padl(1,1)_padu(0,0)_str(2,3)_dil(2,3)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L77)

<a id="case-87df79b91613"></a> `fprop_(2,16,16,64)_(256,2,5,64)_padl(1,1)_padu(0,0)_str(2,3)_dil(2,3)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L48)

<a id="case-5b5086ce95b7"></a> `fprop_(2,16,16,64)_(256,2,5,64)_padl(1,1)_padu(0,0)_str(2,3)_dil(2,3)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L19)

<a id="case-5bb5a4ec6393"></a> `fprop_(2,8,8,32)_(256,3,3,32)_padl(1,1)_padu(1,1)_str(1,1)_dil(1,1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L73)

<a id="case-b3eedcca3585"></a> `fprop_(2,8,8,32)_(256,3,3,32)_padl(1,1)_padu(1,1)_str(1,1)_dil(1,1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L44)

[返回CUTLASS conv2d 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-da2278049)
