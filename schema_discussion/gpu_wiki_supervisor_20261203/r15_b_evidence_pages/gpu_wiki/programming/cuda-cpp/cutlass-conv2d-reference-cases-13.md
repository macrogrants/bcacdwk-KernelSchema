# CUTLASS conv2d · 输入布局和输出哈希的匹配（13）

使用缓存时，必须同时匹配 operation、问题形状、步长/布局、dtype、输入与系数。输出摘要对应这种组合，在另一个架构拿到相同测试名并不能替代实际执行。以下只判断某个组合会使用哪类 oracle，原哈希仍在定版缓存。

<a id="case-bfa436f67231"></a> `fprop_1x23x5x8_12x3_16x3x3_pad_h1w1_stride_h2w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L25)

<a id="case-3f0026ca20e5"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L135)

<a id="case-1cc753f4c31f"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L56)

<a id="case-399f26394dca"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L56)

<a id="case-eeff6d6a42bb"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L56)

<a id="case-5b416b89aae9"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L56)

<a id="case-77b88387616e"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L332)

<a id="case-188542f37eec"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L56)

<a id="case-c998fc372ee9"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `s4nc64hw64_s4c64rsk64_s4nc64hw64_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L78)

<a id="case-a7da7894da2b"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L119)

<a id="case-1323cd43fbcb"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L22)

<a id="case-bfd2023be44b"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L48)

<a id="case-e387afa46df9"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L56)

<a id="case-a45d03c0f95c"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L134)

<a id="case-e64c2cfdea11"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L55)

<a id="case-a38d33ab95cc"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L55)

<a id="case-2d891aa7e256"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L55)

<a id="case-eb9843644762"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L55)

<a id="case-3d4bcb5d2016"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L331)

<a id="case-12b45885f224"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L55)

<a id="case-3a44f66eab03"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `s4nc64hw64_s4c64rsk64_s4nc64hw64_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L77)

<a id="case-2115bfa2e9d3"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L118)

<a id="case-9e173d040e28"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L21)

<a id="case-076b5d3a102e"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L47)

<a id="case-be4e236b63df"></a> `fprop_1x27x23x256_9x7_512x3x3_pad_h0w0_stride_h3w3_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L55)

<a id="case-9be697711bc4"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L143)

<a id="case-b7e67dbe7fe9"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L64)

<a id="case-007efe58dc2d"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L64)

<a id="case-935c0de66731"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L64)

<a id="case-7a1827da2ea9"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L64)

<a id="case-c4877be56272"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L340)

<a id="case-559628e110ae"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L64)

<a id="case-9bd48197df65"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `s4nc64hw64_s4c64rsk64_s4nc64hw64_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L86)

<a id="case-71dacb2f869b"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L127)

<a id="case-1dc23dac33b4"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L30)

<a id="case-621ab7e51c40"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L56)

<a id="case-0a5529144a81"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L64)

<a id="case-508937e17afb"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L142)

<a id="case-852c3efcf329"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L63)

<a id="case-245804a8a408"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L63)

<a id="case-3ebfe9e4d07b"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L63)

<a id="case-f617b1b85c73"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L63)

<a id="case-ac9a3e9b3e57"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L339)

<a id="case-521c6b48e9dd"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L63)

<a id="case-cf12afa67a85"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `s4nc64hw64_s4c64rsk64_s4nc64hw64_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L85)

<a id="case-dda2bc77d98f"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L126)

<a id="case-ed5ec37f35d6"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L29)

<a id="case-a25fdf0d72c4"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L55)

<a id="case-c05739a8fd1e"></a> `fprop_1x27x27x256_14x27_512x3x3_pad_h1w1_stride_h2w1_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L63)

<a id="case-8ad49f069ec1"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L141)

<a id="case-0a835c9ab056"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L62)

<a id="case-bd989b03ad38"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L62)

<a id="case-5aabe63de10d"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L62)

<a id="case-f20ec12f1175"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L62)

<a id="case-8aef6595f51f"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L338)

<a id="case-9d98d98399c2"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L62)

<a id="case-62b09552389b"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `s4nc64hw64_s4c64rsk64_s4nc64hw64_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L84)

<a id="case-e22acb3b44a4"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L125)

<a id="case-15e26d72e6e4"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L28)

<a id="case-4de8c1463e74"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L54)

<a id="case-04f05a6e29ef"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L62)

<a id="case-e805f2985eba"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L140)

<a id="case-4b4f991ec4f0"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L61)

<a id="case-91890853cb1f"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L61)

<a id="case-e3050afe540a"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L61)

<a id="case-73260f37ae33"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L61)

<a id="case-bc3d8e671279"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L337)

<a id="case-ba889f7e18c2"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L61)

<a id="case-a955985198d9"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `s4nc64hw64_s4c64rsk64_s4nc64hw64_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L83)

<a id="case-a892cd38070e"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L124)

<a id="case-867b63efe00a"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L27)

<a id="case-88d40fb06f6e"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L53)

<a id="case-ac9644ceaeb3"></a> `fprop_1x27x27x256_27x14_512x3x3_pad_h1w1_stride_h1w2_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L61)

<a id="case-e2588f4f3b4c"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L137)

<a id="case-108c47b101c6"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L58)

<a id="case-6c093ef453e0"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L58)

<a id="case-0cc61050b006"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L58)

<a id="case-1b713f51cfbd"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L58)

<a id="case-881bd552f31b"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L334)

<a id="case-88145dce5a90"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L58)

<a id="case-8bf46c8b8c8e"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `s4nc64hw64_s4c64rsk64_s4nc64hw64_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L80)

<a id="case-95bfb5710d5c"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L121)

<a id="case-9169a2a7bd89"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L24)

<a id="case-518b19d77d34"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L50)

<a id="case-ccbee97c7f8e"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_conv_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L58)

<a id="case-0bf1091831d0"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L136)

<a id="case-325be9f30a14"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L57)

<a id="case-73eae7348137"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L57)

<a id="case-ba9aa012c476"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm75.txt#L57)

<a id="case-8b5465e75faa"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm80.txt#L57)

<a id="case-c90dfa8d9941"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L333)

<a id="case-e6f577cac2bb"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `hnhwc_hnhwc_hnhwc_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f16_sm80.txt#L57)

<a id="case-4f3a010abc7c"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `s4nc64hw64_s4c64rsk64_s4nc64hw64_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L79)

<a id="case-3a11c7f368ed"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `s4nhwc_s4nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L120)

<a id="case-26dc54596003"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `s8nc32hw32_s8c32rsk32_s8nc32hw32_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32_interleaved.txt#L23)

<a id="case-c96243bbd0a0"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `s8nhwc_s8nhwc_inhwc_i_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_s32.txt#L49)

<a id="case-72c983dcc9af"></a> `fprop_1x27x31x256_12x11_512x3x3_pad_h5w7_stride_h3w4_dil_h1w1_corr_alpha1_beta0` 采用 `tf32nhwc_tf32nhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_tf32_sm80.txt#L57)

<a id="case-f21fafb90d14"></a> `fprop_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_0i_beta0_0i` 采用 `cnhwc_cnhwc_cnhwc_c_c` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L139)

<a id="case-25dd061d50f8"></a> `fprop_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_beta0` 采用 `fnhwc_fnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_simt.txt#L60)

<a id="case-95b1ee03b944"></a> `fprop_1x27x35x256_15x9_512x7x5_pad_h11w7_stride_h3w5_dil_h1w1_conv_alpha1_beta0` 采用 `hnhwc_hnhwc_fnhwc_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_device_tensorop_f32_sm70.txt#L60)

[返回CUTLASS conv2d 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-da2278049)
