# SM80 gemm · 测试定义要求哪些输入（18）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-0074b00e8a44c"></a> **`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L241)

<a id="case-15803b3cb148d"></a> **`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L241)

<a id="case-be32d17b749e5"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align1, 128x64x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L97)

<a id="case-a644845af4384"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align1, 128x64x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L97)

<a id="case-ba7bac8140612"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L62)

<a id="case-e38005ac09173"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L62)

<a id="case-d8ac8c2e010eb"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align4, 128x64x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L205)

<a id="case-5ca174b65a98b"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align4, 128x64x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L205)

<a id="case-3497e04d33881"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L170)

<a id="case-2f2dfa3cb0391"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L170)

<a id="case-c26ed934af207"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align1, 128x64x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L97)

<a id="case-0e9ad3c614db0"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align1, 128x64x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L97)

<a id="case-c2d371bb04989"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L62)

<a id="case-84b4006ad2e37"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L62)

<a id="case-210f2ce1e193b"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align4, 128x64x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L205)

<a id="case-c74cecc48306c"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align4, 128x64x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L205)

<a id="case-98f2ddd9255ac"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L170)

<a id="case-0c459d2c90bad"></a> **`SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L170)

<a id="case-adfe9036b9deb"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L61)

<a id="case-eae23cc4b8eff"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L61)

<a id="case-cfda62e28d5b8"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L139)

<a id="case-287086d7c60d1"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L139)

<a id="case-74bf5c0325924"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L217)

<a id="case-936f7213bfbbb"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L217)

<a id="case-b90939d7b86b8"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L178)

<a id="case-259915487bc42"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L178)

<a id="case-24c64a9a2440d"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L256)

<a id="case-67a426e54dd6b"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L256)

<a id="case-1cce738bdc475"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L100)

<a id="case-23ece94009b0d"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L100)

<a id="case-51ad52728cd0a"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L61)

<a id="case-0f711f2347a8d"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L61)

<a id="case-6cce4b2b145b4"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L139)

<a id="case-fd857ea82abae"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L139)

<a id="case-d1827204c8fef"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L217)

<a id="case-2dbbe724fe434"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L217)

<a id="case-78e5a1601f5e2"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L178)

<a id="case-c64ce8f00b8d4"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L178)

<a id="case-e542817cdb823"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L256)

<a id="case-ffe976a0e395d"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L256)

<a id="case-d591a75565de1"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L100)

<a id="case-b79304b169eb8"></a> **`SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L100)

<a id="case-d1e606d2b195a"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L334)

<a id="case-1aa6d04d93347"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L334)

<a id="case-bdf1504d215fc"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L412)

<a id="case-cf0cb12a2e409"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L412)

<a id="case-8573dbc7a9701"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L373)

<a id="case-2a1f7c7ca3f0d"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L373)

<a id="case-a70d042f62d79"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L451)

<a id="case-76ad5d18ca9c3"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L451)

<a id="case-32a2dcc872ed1"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L295)

<a id="case-c0902873a3172"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L295)

<a id="case-ef13ef36b6883"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L334)

<a id="case-576e40bb15fea"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L334)

<a id="case-09b7a817552f0"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L412)

<a id="case-7dad65e607a57"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L412)

<a id="case-33e67ef4cbcc6"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L373)

<a id="case-c9a0ade59a8ec"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L373)

<a id="case-d036ab89e2cfa"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L451)

<a id="case-95793b5c4223e"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L451)

<a id="case-9cece83455c09"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L295)

<a id="case-33f81cbec660e"></a> **`SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L295)

<a id="case-e73a91de5b46c"></a> **`SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L136)

<a id="case-ac7335d8e780c"></a> **`SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L136)

<a id="case-fdb106192e3e5"></a> **`SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L54)

<a id="case-6240f31e918e6"></a> **`SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L54)

<a id="case-5a3f29aeec37a"></a> **`SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L95)

<a id="case-dde4b90754ad4"></a> **`SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L95)

<a id="case-2fbea05d7cc54"></a> **`SM80_Device_Symm_f64n_f64n_ls_u_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L177)

<a id="case-db613421e6b84"></a> **`SM80_Device_Symm_f64n_f64n_ls_u_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L177)

<a id="case-4140f4637ee8d"></a> **`SM80_Device_Symm_f64n_f64n_ls_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L218)

<a id="case-60d05acee8b24"></a> **`SM80_Device_Symm_f64n_f64n_ls_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L218)

<a id="case-e2bae9b78da7b"></a> **`SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L136)

<a id="case-79a183e13c7bf"></a> **`SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L136)

<a id="case-c9fb1e557be1e"></a> **`SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L54)

<a id="case-227efc347f694"></a> **`SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L54)

<a id="case-4a727e5e14261"></a> **`SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L95)

<a id="case-bc9493b331fa9"></a> **`SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L95)

<a id="case-6f9cf38a6ebcf"></a> **`SM80_Device_Symm_f64n_f64n_rs_u_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L177)

<a id="case-e8504479cddc3"></a> **`SM80_Device_Symm_f64n_f64n_rs_u_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L177)

<a id="case-43e191507845b"></a> **`SM80_Device_Symm_f64n_f64n_rs_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L218)

<a id="case-56d2e4ce992df"></a> **`SM80_Device_Symm_f64n_f64n_rs_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L218)

<a id="case-7a1e21287349d"></a> **`SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L177)

<a id="case-212fae38300a8"></a> **`SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L177)

<a id="case-f73738e9163f6"></a> **`SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L136)

<a id="case-5b0b1a3e4b362"></a> **`SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L136)

<a id="case-32d36c6f482ab"></a> **`SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L54)

<a id="case-9bd3daa8463fd"></a> **`SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L54)

<a id="case-1b079d83b91b2"></a> **`SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L95)

<a id="case-3834e226e9766"></a> **`SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L95)

<a id="case-54213d3b6c4a7"></a> **`SM80_Device_Symm_f64n_f64t_ls_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L218)

<a id="case-ef23166d8e099"></a> **`SM80_Device_Symm_f64n_f64t_ls_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L218)

<a id="case-cdd9f96149f38"></a> **`SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L177)

<a id="case-bd41b880f0d3e"></a> **`SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L177)

<a id="case-900ab53245741"></a> **`SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L136)

<a id="case-00373cbcf01dd"></a> **`SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L136)

<a id="case-409340e87cc3f"></a> **`SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L54)

<a id="case-c46f5eef9b462"></a> **`SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L54)

<a id="case-66ea591452ead"></a> **`SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L95)

<a id="case-a347282e6e8f2"></a> **`SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L95)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
