# SM103 gemm · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-c1327f1ade4d9"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group, 256x128x768_2x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L139)

<a id="case-bf1a07da269a6"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group, 256x128x768_2x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L139)

<a id="case-b06b077c17eee"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group, 512x256x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L61)

<a id="case-35cc10af9101c"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group, 512x256x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L61)

<a id="case-2244f55db5cb7"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L100)

<a id="case-4300ee4dfafa0"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_group, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L100)

<a id="case-2f9963511e341"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_ptr_array, 256x128x768_2x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L139)

<a id="case-5eeae22662492"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_ptr_array, 256x128x768_2x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L139)

<a id="case-dc46ab1f7f3e3"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_ptr_array, 512x256x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L61)

<a id="case-baeeecba7c113"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_ptr_array, 512x256x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L61)

<a id="case-ac5aee23b24ab"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_ptr_array, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L100)

<a id="case-7b328a00f419f"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs16_ptr_array, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L100)

<a id="case-e869e16d9353b"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_group, 256x512x768_2x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L100)

<a id="case-670ddfc6b8836"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_group, 256x512x768_2x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x128.cu#L100)

<a id="case-49d52bb20dd0d"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_group, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L61)

<a id="case-236aa94ea278b"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_group, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_1sm_128x192.cu#L61)

<a id="case-62711df70f204"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_ptr_array, 256x512x768_2x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L100)

<a id="case-3c2751fcfc900"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_ptr_array, 256x512x768_2x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x128.cu#L100)

<a id="case-6e89865d9c455"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_ptr_array, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L61)

<a id="case-a8002b1eb68b4"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_1sm_f32_vs32_ptr_array, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_1sm_128x192.cu#L61)

<a id="case-89db594902c11"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs16_group, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L100)

<a id="case-82317cffec48e"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs16_group, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L100)

<a id="case-15102d71576eb"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs16_group, 512x512x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L100)

<a id="case-46f6f994e089c"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs16_group, 512x512x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L100)

<a id="case-712ba5b5dea54"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs16_ptr_array, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L100)

<a id="case-da96103282257"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs16_ptr_array, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L100)

<a id="case-884813d86fbf0"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs16_ptr_array, 512x512x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L100)

<a id="case-5402e0b3750b9"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs16_ptr_array, 512x512x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L100)

<a id="case-e43436f53dc5c"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_group, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L61)

<a id="case-d350d89eea4f6"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_group, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x192.cu#L61)

<a id="case-2d178b5788df1"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_group, 512x512x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L61)

<a id="case-aef1d8444f31a"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_group, 512x512x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_group_2sm_256x256.cu#L61)

<a id="case-d76bc8bc315fa"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_array, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L61)

<a id="case-20f4209a15582"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_array, 512x384x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x192.cu#L61)

<a id="case-cfa6d3709e0fd"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_array, 512x512x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L61)

<a id="case-e4cb696f6bd21"></a> **`SM103_Device_Gemm_e2m1t_e2m1n_f32t_tensorop_2sm_f32_vs32_ptr_array, 512x512x768_4x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestSmall` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm103_gemm_f4_f4_f32_tensor_op_f32_ptr_array_2sm_256x256.cu#L61)

[返回SM103 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-aaa935d5b)
