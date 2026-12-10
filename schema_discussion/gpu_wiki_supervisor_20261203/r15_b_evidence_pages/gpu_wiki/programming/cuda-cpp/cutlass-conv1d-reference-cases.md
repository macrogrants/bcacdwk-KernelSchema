# CUTLASS conv1d · 输入布局和输出哈希的匹配

使用缓存时，必须同时匹配 operation、问题形状、步长/布局、dtype、输入与系数。输出摘要对应这种组合，在另一个架构拿到相同测试名并不能替代实际执行。以下只判断某个组合会使用哪类 oracle，原哈希仍在定版缓存。

<a id="case-839dc92c7c03"></a> `dgrad_(1,8,64)_(64,1,16)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_dgrad_device_tensorop_sm90.txt#L2)

<a id="case-bf1d5f615765"></a> `dgrad_(1,8,64)_(64,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_dgrad_device_tensorop_sm90.txt#L1)

<a id="case-2ce28d6358b0"></a> `dgrad_(2,13,256)_(256,3,64)_padl(0)_padu(1)_str(1)_dil(2)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_dgrad_device_tensorop_sm90.txt#L8)

<a id="case-af580814fde3"></a> `dgrad_(2,6,64)_(64,3,256)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_dgrad_device_tensorop_sm90.txt#L5)

<a id="case-0a6471d4f02f"></a> `dgrad_(2,6,64)_(64,4,256)_padl(0)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_dgrad_device_tensorop_sm90.txt#L7)

<a id="case-3cada1eda037"></a> `dgrad_(2,8,32)_(32,3,256)_padl(1)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_dgrad_device_tensorop_sm90.txt#L6)

<a id="case-67fde0864df2"></a> `dgrad_(2,8,64)_(64,1,96)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_dgrad_device_tensorop_sm90.txt#L3)

<a id="case-f647de6e135d"></a> `dgrad_(7,8,64)_(64,1,256)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_dgrad_device_tensorop_sm90.txt#L4)

<a id="case-94fbc11c7fdb"></a> `fprop_(1,8,64)_(16,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L60)

<a id="case-eaa29bcc647c"></a> `fprop_(1,8,64)_(16,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L31)

<a id="case-a397a6666383"></a> `fprop_(1,8,64)_(16,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L2)

<a id="case-5f25d58f6450"></a> `fprop_(1,8,64)_(64,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L59)

<a id="case-cc429f781960"></a> `fprop_(1,8,64)_(64,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L30)

<a id="case-650e45b38421"></a> `fprop_(1,8,64)_(64,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L1)

<a id="case-9eaba8d7d234"></a> `fprop_(2,8,32)_(256,3,32)_padl(1)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L64)

<a id="case-e2a09ef5d002"></a> `fprop_(2,8,32)_(256,3,32)_padl(1)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L35)

<a id="case-c2cc02193f51"></a> `fprop_(2,8,32)_(256,3,32)_padl(1)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L6)

<a id="case-77bb70013b4f"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L63)

<a id="case-4c3546711d31"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L34)

<a id="case-79d3dec9f984"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L5)

<a id="case-edbab7c29aa6"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(1)_str(1)_dil(2)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L67)

<a id="case-b637a67586d7"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(1)_str(1)_dil(2)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L38)

<a id="case-6c710ff9afd0"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(1)_str(1)_dil(2)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L9)

<a id="case-0cf106924e90"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(1)_str(2)_dil(1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L66)

<a id="case-6fef7cac4946"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(1)_str(2)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L37)

<a id="case-fd12f1ffd88c"></a> `fprop_(2,8,64)_(256,3,64)_padl(0)_padu(1)_str(2)_dil(1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L8)

<a id="case-958a1f4fbdb5"></a> `fprop_(2,8,64)_(256,4,64)_padl(0)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L65)

<a id="case-03ac38a8246d"></a> `fprop_(2,8,64)_(256,4,64)_padl(0)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L36)

<a id="case-5b9a60f700ed"></a> `fprop_(2,8,64)_(256,4,64)_padl(0)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L7)

<a id="case-a71227a08301"></a> `fprop_(2,8,64)_(96,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L61)

<a id="case-af300fc5556a"></a> `fprop_(2,8,64)_(96,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L32)

<a id="case-e17a1590682b"></a> `fprop_(2,8,64)_(96,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L3)

<a id="case-05698582b9ac"></a> `fprop_(7,8,64)_(256,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `f_f_f_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L62)

<a id="case-4646c0403075"></a> `fprop_(7,8,64)_(256,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_f` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L33)

<a id="case-bc380d40d1d0"></a> `fprop_(7,8,64)_(256,1,64)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `s8_s8_s8_i` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_fprop_device_tensorop_sm90.txt#L4)

<a id="case-c6ec661341e1"></a> `wgrad_(1,8,16)_(1,8,128)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L2)

<a id="case-a8a2b415fed7"></a> `wgrad_(1,8,64)_(1,8,128)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L1)

<a id="case-97d152a58265"></a> `wgrad_(2,4,256)_(2,8,128)_padl(0)_padu(1)_str(2)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L8)

<a id="case-9e14d40a4564"></a> `wgrad_(2,5,256)_(2,8,128)_padl(0)_padu(1)_str(1)_dil(2)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L9)

<a id="case-724d90f620ad"></a> `wgrad_(2,6,256)_(2,8,128)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L5)

<a id="case-2ed15905c89e"></a> `wgrad_(2,6,256)_(2,8,128)_padl(0)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L7)

<a id="case-af578b92f054"></a> `wgrad_(2,8,256)_(2,8,128)_padl(1)_padu(1)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L6)

<a id="case-8ae3bd197610"></a> `wgrad_(2,8,96)_(2,8,128)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L3)

<a id="case-79662b11f1a9"></a> `wgrad_(7,8,256)_(7,8,128)_padl(0)_padu(0)_str(1)_dil(1)_corr_alpha1_beta0` 采用 `h_h_h_h` 的输入、累加和输出编码。原缓存键含 3 份输入哈希，含参考 D 哈希。 [独立准入的定版缓存](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/data/hashes/cached_results_cutlass_test_unit_conv_wgrad_device_tensorop_sm90.txt#L4)

[返回CUTLASS conv1d 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-da2278049)
