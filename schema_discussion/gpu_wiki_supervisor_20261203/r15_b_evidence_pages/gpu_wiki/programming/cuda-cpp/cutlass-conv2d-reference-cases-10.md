# CUTLASS conv2d · 输入布局和输出哈希的匹配（10）

使用缓存时，必须同时匹配 operation、问题形状、步长/布局、dtype、输入与系数。输出摘要对应这种组合，在另一个架构拿到相同测试名并不能替代实际执行。以下只判断某个组合会使用哪类 oracle，原哈希仍在定版缓存。

<a id="case-d63f4e714781"></a> `fprop_1x15x19x48_15x19_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L38)

<a id="case-473267a384c6"></a> `fprop_1x15x19x48_15x19_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L37)

<a id="case-54fb0f5d9ef5"></a> `fprop_1x15x19x64_15x19_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L109)

<a id="case-de757fe1f921"></a> `fprop_1x15x19x64_15x19_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L12)

<a id="case-687f96ffd4a9"></a> `fprop_1x15x19x64_15x19_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L108)

<a id="case-a1d97d7563c7"></a> `fprop_1x15x19x64_15x19_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L11)

<a id="case-2bb52f1c0fdf"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L117)

<a id="case-365f26242f8f"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L38)

<a id="case-42654e00adbc"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L38)

<a id="case-398cce12c1a9"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L38)

<a id="case-c2757ae2f0fe"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L38)

<a id="case-b79c2e6c6171"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L314)

<a id="case-157ac4b83276"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L38)

<a id="case-70f521f77849"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L103)

<a id="case-022c50aa2898"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L6)

<a id="case-91426b28bcc6"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L32)

<a id="case-0395ae224537"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L38)

<a id="case-2856dffe43f3"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L116)

<a id="case-15c3c7d71255"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L37)

<a id="case-7a85b165fcb2"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L37)

<a id="case-3c06cf0a7414"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L37)

<a id="case-4c19c4a1e1b9"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L37)

<a id="case-8f15f03f7c66"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L313)

<a id="case-0fc38f3767d8"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L37)

<a id="case-bdc7c40f91d4"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L102)

<a id="case-008e3ec299ca"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L5)

<a id="case-3b3f4930c04d"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L31)

<a id="case-b3949aab590f"></a> `fprop_1x16x16x160_17x16_224x2x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L37)

<a id="case-94f533570177"></a> `fprop_1x16x24x66_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L125)

<a id="case-6f1ab0825bab"></a> `fprop_1x16x24x66_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L124)

<a id="case-4558f215e1db"></a> `fprop_1x16x24x68_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L46)

<a id="case-e960339fd46e"></a> `fprop_1x16x24x68_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L46)

<a id="case-02facf823eb1"></a> `fprop_1x16x24x68_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L45)

<a id="case-f1d8549958a8"></a> `fprop_1x16x24x68_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L45)

<a id="case-f6e5a6641c02"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L46)

<a id="case-14a99dae2400"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L46)

<a id="case-789151ce37fe"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L46)

<a id="case-3593979f112c"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L322)

<a id="case-9a36f94de4f8"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L46)

<a id="case-d05f380c09d8"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L45)

<a id="case-709684f627e0"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L45)

<a id="case-dfd362cc9f09"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L45)

<a id="case-9bdf600e058a"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L321)

<a id="case-e93892ff7ec2"></a> `fprop_1x16x24x72_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L45)

<a id="case-8a3054fa3e3f"></a> `fprop_1x16x24x80_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L40)

<a id="case-e7cc8833926f"></a> `fprop_1x16x24x80_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L39)

<a id="case-0f6eae2b8e97"></a> `fprop_1x16x24x96_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L111)

<a id="case-e535282f5698"></a> `fprop_1x16x24x96_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_conv_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L14)

<a id="case-afffcc389dc0"></a> `fprop_1x16x24x96_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L110)

<a id="case-04051c95be68"></a> `fprop_1x16x24x96_16x24_96x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L13)

<a id="case-be4ffada1cc9"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_0i_beta2_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L158)

<a id="case-c620cb5e3b19"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L79)

<a id="case-8c15dd594213"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L79)

<a id="case-390b3a89f2b5"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L79)

<a id="case-3d3c3688c5f3"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L79)

<a id="case-ab0a4e578f46"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L80)

<a id="case-d789b15c65bd"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L81)

<a id="case-2ba99ce79161"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L82)

<a id="case-c7a9e280363b"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L83)

<a id="case-144d56c38a8b"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L84)

<a id="case-e75179b50713"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L85)

<a id="case-a0390d8ae649"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L86)

<a id="case-1891c416c32e"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L87)

<a id="case-b2676b7f07a4"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L88)

<a id="case-8cc943d1231c"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L355)

<a id="case-edb285b500c7"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L79)

<a id="case-18a524cb8a6a"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L138)

<a id="case-7e7a24016ffd"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L71)

<a id="case-30e2bc7b297e"></a> `fprop_1x17x11x288_17x11_160x3x3_pad_h1w1_stride_h1w1_dil_h1w1_corr_alpha2_beta2` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L79)

<a id="case-d48392cf41a4"></a> `fprop_1x17x19x16_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L24)

<a id="case-aa32df68f2b5"></a> `fprop_1x17x19x16_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L23)

<a id="case-f4f5aa2d44ff"></a> `fprop_1x17x19x2_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L103)

<a id="case-d4f632a030c4"></a> `fprop_1x17x19x2_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L102)

<a id="case-8f25a477783a"></a> `fprop_1x17x19x32_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L95)

<a id="case-eed28854b8eb"></a> `fprop_1x17x19x32_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L94)

<a id="case-e0e4b87a6aee"></a> `fprop_1x17x19x4_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L24)

<a id="case-c416e1583bfd"></a> `fprop_1x17x19x4_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L24)

<a id="case-d8cb203083be"></a> `fprop_1x17x19x4_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L23)

<a id="case-9be710d006fc"></a> `fprop_1x17x19x4_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L23)

<a id="case-efa593a80f2c"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L24)

<a id="case-ef0af45d7be7"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L24)

<a id="case-ab3101a88714"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L24)

<a id="case-88d567bc61ff"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L758)

<a id="case-809e42ead561"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L300)

<a id="case-b05753f0b2b5"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L24)

<a id="case-4e279d244bbb"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L23)

<a id="case-baf9495326ad"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L23)

<a id="case-3f976b2ddf94"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L23)

<a id="case-2a1b1f48fca5"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L757)

<a id="case-e15d4afab95f"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L299)

<a id="case-ea5b1debb741"></a> `fprop_1x17x19x8_9x10_16x2x2_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L23)

<a id="case-1656a0f5b8c4"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L115)

<a id="case-89c6bb759c47"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L36)

<a id="case-fa06d237e517"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L36)

<a id="case-6eb9efeee773"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L36)

<a id="case-337be662f2ed"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L36)

<a id="case-6558c662ea16"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L312)

<a id="case-1bd06f355f9f"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L36)

<a id="case-7fe44b614df2"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L101)

<a id="case-260c3be34a16"></a> `fprop_1x19x37x160_10x19_224x3x3_pad_h1w1_stride_h2w2_dil_h1w1_conv_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L4)

[返回CUTLASS conv2d 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-da2278049)
