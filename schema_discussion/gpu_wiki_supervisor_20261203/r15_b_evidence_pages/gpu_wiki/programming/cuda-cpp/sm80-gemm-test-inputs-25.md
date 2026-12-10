# SM80 gemm · 测试定义要求哪些输入（25）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-843d03090ae81"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L381)

<a id="case-805b3582fd333"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L381)

<a id="case-11cd917e6654b"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L461)

<a id="case-bcb0d866427f3"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L461)

<a id="case-c93930ee9d47f"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L301)

<a id="case-75ea412483be7"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L301)

<a id="case-03e79674f53a6"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_l_nu_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L125)

<a id="case-3a26bbb652bcd"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_l_nu_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L125)

<a id="case-ac42577eaecf1"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_l_nu_tensor_op_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L221)

<a id="case-3b7fbe0374964"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_l_nu_tensor_op_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L221)

<a id="case-58a1d2ecdfb47"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align1, 128x64x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L93)

<a id="case-5807471581f55"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align1, 128x64x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L93)

<a id="case-00659cd485a09"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L62)

<a id="case-bc50fe867f034"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L62)

<a id="case-34e33c129d0bc"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align4, 128x64x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L189)

<a id="case-5115760f6c881"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align4, 128x64x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L189)

<a id="case-f15b7da291902"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L158)

<a id="case-1ff6b2ab98ceb"></a> **`SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L158)

<a id="case-1d49946647c75"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L55)

<a id="case-bc8e952f99880"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L55)

<a id="case-0d6b3596eb22a"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L90)

<a id="case-345845173f03a"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L90)

<a id="case-5251c1b6f58a1"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L170)

<a id="case-c14041c07133c"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L170)

<a id="case-64226dbe518d8"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L130)

<a id="case-9488466f7e5a9"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L130)

<a id="case-11c7bf549f998"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L210)

<a id="case-b08c66438289f"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L210)

<a id="case-15a8fb51bb159"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L290)

<a id="case-a6517e31a3537"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L290)

<a id="case-820dd69270483"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L370)

<a id="case-687893b5ebc8f"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L370)

<a id="case-56283b753b72c"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L330)

<a id="case-13a87d452e6f8"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L330)

<a id="case-2711ddfc19ca9"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L410)

<a id="case-a15c6324f44ec"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L410)

<a id="case-1481cb966f4fb"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L250)

<a id="case-264c722f35ebe"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L250)

<a id="case-90c992cb35068"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_nu_tensor_op_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L220)

<a id="case-5f02e581f49dc"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_nu_tensor_op_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L220)

<a id="case-9f0d0dd7bdadd"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L61)

<a id="case-9d3e6d49a8d17"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L61)

<a id="case-609c0d64a0585"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L180)

<a id="case-2ebc5028d98f7"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L180)

<a id="case-c2f564b1c992c"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L140)

<a id="case-8e30cedc7f050"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L140)

<a id="case-7099abe5e5e6e"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L101)

<a id="case-ba25df5625d00"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L101)

<a id="case-4cf1aed915e56"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L383)

<a id="case-dc674a7582551"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L383)

<a id="case-2ce5f488e2fc9"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L342)

<a id="case-19c85da357f77"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L342)

<a id="case-db0be41785914"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L423)

<a id="case-e88a388b05c86"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L423)

<a id="case-94ac71347d05e"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L260)

<a id="case-973c63a0b88c9"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L260)

<a id="case-176f156e30a25"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_un_tensor_op_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L300)

<a id="case-d36475df13462"></a> **`SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_un_tensor_op_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L300)

<a id="case-ec0dce3599cc3"></a> **`SM80_gemm_threadblock_congruous, tensor_op_128x128x16_64x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×16；warp tile 64×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L140)

<a id="case-a3698c84791ed"></a> **`SM80_gemm_threadblock_congruous, tensor_op_128x128x16_64x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×16；warp tile 64×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L140)

<a id="case-d168f49f77ff3"></a> **`SM80_gemm_threadblock_congruous, tensor_op_128x64x16_64x32x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×16；warp tile 64×32×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L74)

<a id="case-81c124c4eb09f"></a> **`SM80_gemm_threadblock_congruous, tensor_op_128x64x16_64x32x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×16；warp tile 64×32×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L74)

<a id="case-6d963a9feae56"></a> **`SM80_gemm_threadblock_congruous, tensor_op_64x128x16_32x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×16；warp tile 32×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L107)

<a id="case-7480616afdbdf"></a> **`SM80_gemm_threadblock_congruous, tensor_op_64x128x16_32x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×16；warp tile 32×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L107)

<a id="case-69c5eb8aac748"></a> **`SM80_gemm_threadblock_congruous, tensor_op_64x64x16_64x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×16；warp tile 64×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L41)

<a id="case-e6c52d0d063d7"></a> **`SM80_gemm_threadblock_congruous, tensor_op_64x64x16_64x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×16；warp tile 64×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L41)

<a id="case-047bc5b1366cd"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_128x128x16_64x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×16；warp tile 64×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L469)

<a id="case-b2416c5cafc64"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_128x128x16_64x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×128×16；warp tile 64×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L469)

<a id="case-82ed5ed22b510"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_128x64x16_64x32x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×16；warp tile 64×32×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L405)

<a id="case-58909ac2add2a"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_128x64x16_64x32x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×64×16；warp tile 64×32×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L405)

<a id="case-b87a643b4f812"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_32x32x16_16x16x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×32×16；warp tile 16×16×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L274)

<a id="case-efca0e0066684"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_32x32x16_16x16x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×32×16；warp tile 16×16×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L274)

<a id="case-563dda9b8f701"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_32x64x16_16x32x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×64×16；warp tile 16×32×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L307)

<a id="case-a21a6c1bda143"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_32x64x16_16x32x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 32×64×16；warp tile 16×32×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L307)

<a id="case-9f96a5c31f577"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_64x128x16_32x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×16；warp tile 32×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L437)

<a id="case-aecb5cb8df7c2"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_64x128x16_32x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×128×16；warp tile 32×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L437)

<a id="case-d76875b9bd188"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_64x32x16_32x16x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×32×16；warp tile 32×16×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L340)

<a id="case-3c62d4f529d40"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_64x32x16_32x16x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×32×16；warp tile 32×16×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L340)

<a id="case-2b461efeab21c"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_64x64x16_32x32x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×16；warp tile 32×32×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L373)

<a id="case-8f8c5bca84b00"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_64x64x16_32x32x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×16；warp tile 32×32×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L373)

<a id="case-c767c0123cf03"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_64x64x16_64x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×16；warp tile 64×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L241)

<a id="case-636cdf52e7dda"></a> **`SM80_gemm_threadblock_crosswise, tensor_op_64x64x16_64x64x16_16x8x4`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×16；warp tile 64×64×16；单条指令形状 16×8×4。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm80.cu#L241)

<a id="case-36c9ff9653196"></a> **`SM80_gemm_threadblock_planar_complex_congruous, tensor_op_64x64x32_64x64x32_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 32×32×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_planar_complex_sm80.cu#L44)

<a id="case-6bfb139cb33be"></a> **`SM80_gemm_threadblock_planar_complex_congruous, tensor_op_64x64x32_64x64x32_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；CTA tile 64×64×32；warp tile 32×32×32；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_planar_complex_sm80.cu#L44)

<a id="case-710c973e9dce5"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x16x16_16x8x8_nt`**。形状 16×16×16；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L328)

<a id="case-37f2ee29f103c"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x16x16_16x8x8_nt`**。形状 16×16×16；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L328)

<a id="case-412fb6918c5d0"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x16x16_16x8x8_tn`**。形状 16×16×16；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::RowMajorTensorOpMultiplicand64bCrosswise`；B 的存储布局 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L530)

<a id="case-ce8c11d27225e"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x16x16_16x8x8_tn`**。形状 16×16×16；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::RowMajorTensorOpMultiplicand64bCrosswise`；B 的存储布局 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L530)

<a id="case-8de01915e2daa"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x16x8_16x8x8_nt`**。形状 16×16×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L301)

<a id="case-d71a794ed7f38"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x16x8_16x8x8_nt`**。形状 16×16×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L301)

<a id="case-556036d58d321"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x16x8_16x8x8_tn`**。形状 16×16×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::RowMajorTensorOpMultiplicand64bCrosswise`；B 的存储布局 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L502)

<a id="case-5664c5109d57a"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x16x8_16x8x8_tn`**。形状 16×16×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::RowMajorTensorOpMultiplicand64bCrosswise`；B 的存储布局 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L502)

<a id="case-7b439e08623d7"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x32x8_16x8x8_nt`**。形状 16×32×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L355)

<a id="case-97db9d7158479"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 16x32x8_16x8x8_nt`**。形状 16×32×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L355)

<a id="case-56c17e3bf84e6"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 32x16x8_16x16x8_nt`**。形状 32×16×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L382)

<a id="case-fab52efd17e2c"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 32x16x8_16x16x8_nt`**。形状 32×16×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L382)

<a id="case-dd35b413d6bbc"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 32x32x8_16x8x8_ct`**。形状 32×32×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L466)

<a id="case-2d96fe042b94d"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 32x32x8_16x8x8_ct`**。形状 32×32×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L466)

<a id="case-e65089e87a444"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 32x32x8_16x8x8_nh`**。形状 32×32×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_complex_sm80.cu#L437)

<a id="case-940605f5d84be"></a> **`SM80_warp_gemm_complex_tensor_op_f32, 32x32x8_16x8x8_nh`**。形状 32×32×8；单条指令形状 16×8×8；元素类型 `complex<float>`；C 元素 `complex<float>`；A 的存储布局 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`；B 的存储布局 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_complex_sm80.cu#L437)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
