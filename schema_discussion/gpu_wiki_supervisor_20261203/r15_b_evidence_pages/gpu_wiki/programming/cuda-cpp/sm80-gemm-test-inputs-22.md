# SM80 gemm · 测试定义要求哪些输入（22）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-a4dac85d30fe1"></a> **`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L159)

<a id="case-affe622f110f3"></a> **`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L159)

<a id="case-79d96818e4572"></a> **`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L124)

<a id="case-6f33b0b62f4d3"></a> **`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L124)

<a id="case-f48e7f3c05c3a"></a> **`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L54)

<a id="case-5c6d5e3e2c8e1"></a> **`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L54)

<a id="case-e96ebea00268f"></a> **`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L89)

<a id="case-0bbaaeb0d48f0"></a> **`SM80_Device_Syrk_f64t_f64n_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L89)

<a id="case-a2cc4730fea18"></a> **`SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L266)

<a id="case-32d77d6f3577a"></a> **`SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L266)

<a id="case-6f3a480c0e550"></a> **`SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L230)

<a id="case-8275a63c29276"></a> **`SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L230)

<a id="case-5e9da67c07153"></a> **`SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L194)

<a id="case-b0334b3606ed7"></a> **`SM80_Device_Syrk_f64t_f64n_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64t_f64n_tensor_op_f64_sm80.cu#L194)

<a id="case-3a191241ae0a1"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 128x128x16_64x64x16`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L295)

<a id="case-ed246f4206d04"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 128x128x16_64x64x16`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L295)

<a id="case-3d158ee02db34"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L194)

<a id="case-997ad3248309e"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L194)

<a id="case-0a4eed03ec9b9"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L54)

<a id="case-4404581517156"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L54)

<a id="case-5ae46b4720f29"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 128x64x32_64x32x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L260)

<a id="case-06439c96e71e8"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 128x64x32_64x32x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L260)

<a id="case-ec6f5b44a4ca7"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L89)

<a id="case-210118746c542"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L89)

<a id="case-199d8db236918"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L159)

<a id="case-af5740fef93b4"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L159)

<a id="case-58f03e608ad26"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 64x128x16_32x64x16`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L330)

<a id="case-d07afd369c8a0"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 64x128x16_32x64x16`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L330)

<a id="case-73a10231dfad6"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 64x128x32_32x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L227)

<a id="case-4180dd73c09bb"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 64x128x32_32x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L227)

<a id="case-2f3f0245ee3aa"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L124)

<a id="case-ff335d87171ac"></a> **`SM80_Device_Syrk_tf32n_f32t_l_tensor_op_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L124)

<a id="case-9530fd0040deb"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L506)

<a id="case-2b3621819938f"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L506)

<a id="case-03e0879c15d49"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L366)

<a id="case-18b9414b40745"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L366)

<a id="case-154f3b577b842"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L401)

<a id="case-1911679ddbf9d"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L401)

<a id="case-e326935a71391"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L471)

<a id="case-7cec5192a47ac"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L471)

<a id="case-253ded3591d72"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L436)

<a id="case-de644ded03a07"></a> **`SM80_Device_Syrk_tf32n_f32t_u_tensor_op_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32n_f32t_tensor_op_f32_sm80.cu#L436)

<a id="case-240dea8093d75"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 128x128x16_64x64x16`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L295)

<a id="case-2c23594040e99"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 128x128x16_64x64x16`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L295)

<a id="case-74e20ce866d90"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L194)

<a id="case-fac328e6cd4a8"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L194)

<a id="case-7698ed71aeac9"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L54)

<a id="case-a17a713b65814"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L54)

<a id="case-9e6f907d3ed6f"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 128x64x32_64x32x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L260)

<a id="case-de0349c6a943d"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 128x64x32_64x32x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L260)

<a id="case-07766c4ff72c1"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L89)

<a id="case-2ee40892f3b1c"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L89)

<a id="case-f09ed3c2ab0a0"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L159)

<a id="case-0e84238f10387"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L159)

<a id="case-0ccfc47a78ba1"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 64x128x16_32x64x16`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L330)

<a id="case-740e6c495cd36"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 64x128x16_32x64x16`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L330)

<a id="case-c87bccfc53e2a"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 64x128x32_32x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L227)

<a id="case-226d4c6ed0cc0"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 64x128x32_32x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L227)

<a id="case-25660de033fd3"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L124)

<a id="case-3acc78ade4a6a"></a> **`SM80_Device_Syrk_tf32t_f32t_l_tensor_op_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L124)

<a id="case-ee6d521c1c0ed"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L506)

<a id="case-36291a294f149"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L506)

<a id="case-50ac9fa7f8205"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L366)

<a id="case-a2d0d1894110b"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L366)

<a id="case-f5a55cb6d0636"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L401)

<a id="case-ac13ca2268b1c"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L401)

<a id="case-db568aeba7ba4"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L471)

<a id="case-441d9db5c56c2"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L471)

<a id="case-9ef0df3a0e633"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L436)

<a id="case-9a4393d7470d1"></a> **`SM80_Device_Syrk_tf32t_f32t_u_tensor_op_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_tf32t_f32t_tensor_op_f32_sm80.cu#L436)

<a id="case-604147ff1d5d8"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_nu_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L55)

<a id="case-881592d577a6e"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_nu_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L55)

<a id="case-7852be4872433"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_nu_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L55)

<a id="case-6d13879125640"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_nu_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L55)

<a id="case-bf4471aea3629"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_un_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L180)

<a id="case-a6ad588d23d8e"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_un_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L180)

<a id="case-1bb364ae397ae"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_un_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L180)

<a id="case-cfc17cfb42e51"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_un_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L180)

<a id="case-344463839cfb7"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_nu_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L98)

<a id="case-fd20bfbef20ed"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_nu_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L98)

<a id="case-6472e1fe35934"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_nu_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L98)

<a id="case-000f5b7b85dac"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_nu_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L98)

<a id="case-e087bd88dd20f"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_un_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L223)

<a id="case-e9663642f640c"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_un_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L223)

<a id="case-f1dd84776fedf"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_un_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L223)

<a id="case-163dc64f54226"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_un_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L223)

<a id="case-73377821e936e"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_nu_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L139)

<a id="case-0a3d6c5cfa73d"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_nu_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L139)

<a id="case-9d26a328c42d7"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_nu_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L139)

<a id="case-a9ef9e1b8066c"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_nu_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L139)

<a id="case-207ea9f4cf271"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_un_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L264)

<a id="case-d5628e9c4ae97"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_un_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L264)

<a id="case-d8c614c2530c7"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_un_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L264)

<a id="case-0d5ff5cf86103"></a> **`SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_un_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L264)

<a id="case-5561634337ab8"></a> **`SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L137)

<a id="case-529a0613a6e68"></a> **`SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L137)

<a id="case-c9db91b0de114"></a> **`SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L96)

<a id="case-a8f0779717008"></a> **`SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L96)

<a id="case-f59e7aa8e96d1"></a> **`SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_un_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L260)

<a id="case-5fcd1d0e01147"></a> **`SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_un_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L260)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
