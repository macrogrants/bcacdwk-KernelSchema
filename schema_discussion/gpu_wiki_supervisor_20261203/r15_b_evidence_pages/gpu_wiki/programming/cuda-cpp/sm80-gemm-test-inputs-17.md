# SM80 gemm · 测试定义要求哪些输入（17）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-4cb10eab1fc54"></a> **`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x128x128_32x64x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L149)

<a id="case-7acd7d90145d9"></a> **`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x128x128_32x64x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L149)

<a id="case-3699d0efd4428"></a> **`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x256x128_64x64x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L130)

<a id="case-3e21a2221d902"></a> **`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x256x128_64x64x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L130)

<a id="case-1adb2e9997330"></a> **`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x64x128_32x32x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L187)

<a id="case-24c1e143ed611"></a> **`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x64x128_32x32x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L187)

<a id="case-5cb2c92117599"></a> **`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x64x256_32x32x256`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L245)

<a id="case-5570c73c31e52"></a> **`SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32, 64x64x256_32x32x256`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L245)

<a id="case-5b847443529c8"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_l_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L55)

<a id="case-835beb1d5fcc1"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_l_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L55)

<a id="case-548a90d65102d"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_l_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L55)

<a id="case-63a1ba6bb9297"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_l_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L55)

<a id="case-3faeb4fd5b936"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L94)

<a id="case-161440fd58536"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L94)

<a id="case-bd9a40a568eec"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L133)

<a id="case-71a8bf4124892"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L133)

<a id="case-43ccbd9493bc6"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L94)

<a id="case-043b564d0d4c3"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L94)

<a id="case-a5d2cdd939fab"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_fast_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L133)

<a id="case-2928417841874"></a> **`SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_fast_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L133)

<a id="case-708a910ca1e5d"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_l_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L55)

<a id="case-2822cc46942c0"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_l_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L55)

<a id="case-3a035547a420f"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_l_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L55)

<a id="case-e8d8bdf53b4d5"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_l_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L55)

<a id="case-80a48a4d4fb26"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L94)

<a id="case-6a5eeb9154ba3"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L94)

<a id="case-ba8e800daf6af"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L133)

<a id="case-93415554bca9d"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L133)

<a id="case-53dc37cde6bb2"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L94)

<a id="case-48c53f7f2b07f"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_fast_f32, 32x32x16_16x16x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L94)

<a id="case-328690661d6f5"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_fast_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L133)

<a id="case-6c395aa25f0f3"></a> **`SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_fast_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L133)

<a id="case-8c0244e2faee7"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L55)

<a id="case-79dad8d85a718"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L55)

<a id="case-3ce1284f95de9"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L55)

<a id="case-4fc984fe4745b"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L55)

<a id="case-f1ec10e6310f9"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L94)

<a id="case-60207bb978a6f"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L94)

<a id="case-7025bcef5be4d"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L133)

<a id="case-98ca0ba8368d4"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L133)

<a id="case-7d4f82aea4542"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L94)

<a id="case-549061bba8ab6"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L94)

<a id="case-36115dd6888be"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64_gaussian, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L133)

<a id="case-72a9127cb4869"></a> **`SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64_gaussian, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L133)

<a id="case-e803a79aada96"></a> **`SM80_Device_Symm_cf64n_cf64n_rs_l_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L55)

<a id="case-c09825da45048"></a> **`SM80_Device_Symm_cf64n_cf64n_rs_l_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L55)

<a id="case-f25b0dd9e9cf3"></a> **`SM80_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L94)

<a id="case-127abd7589ad8"></a> **`SM80_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L94)

<a id="case-0ecdb653e7d03"></a> **`SM80_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L133)

<a id="case-2eebb19a29b87"></a> **`SM80_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L133)

<a id="case-edefec3145bdf"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L61)

<a id="case-2b107d8d19bc8"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L61)

<a id="case-087b89c6190f1"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L139)

<a id="case-546f9474f933f"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L139)

<a id="case-06c66e971ef59"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L217)

<a id="case-2f3c40a26cbb2"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L217)

<a id="case-8e200e1dd6edb"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L178)

<a id="case-433f6861df8b6"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L178)

<a id="case-0d19c22af6948"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L256)

<a id="case-a82c48463c23f"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L256)

<a id="case-88b9e92dfe7f3"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L100)

<a id="case-a4974b855418c"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L100)

<a id="case-9c3ba941aee2c"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L61)

<a id="case-529f16095193b"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align1, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L61)

<a id="case-69ef0fcb7a419"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L139)

<a id="case-56c4d01c4a0ce"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L139)

<a id="case-b08b553d1b165"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L217)

<a id="case-c8b0aa8c3960b"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L217)

<a id="case-8ba9e305fbaed"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L178)

<a id="case-f231aaefb4dfb"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 256x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L178)

<a id="case-c5754547f2017"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L256)

<a id="case-a848d78a19647"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 256x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L256)

<a id="case-5ae77f0de95d4"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L100)

<a id="case-ecdcb59f236fd"></a> **`SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L100)

<a id="case-3b501a5a23491"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L334)

<a id="case-bcb456b1486f1"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L334)

<a id="case-c6dc62b3de84c"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L412)

<a id="case-de21bf9f80431"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L412)

<a id="case-0d8c4a5b702fa"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L373)

<a id="case-d055a7a9a8347"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L373)

<a id="case-41960d23c5276"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L451)

<a id="case-e9c15cdf9beb8"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L451)

<a id="case-894071907802d"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L295)

<a id="case-0a88398ac623f"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L295)

<a id="case-624a881e77738"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L334)

<a id="case-89e2c9f8077c4"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 128x128x16_64x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L334)

<a id="case-98a9f873a7282"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L412)

<a id="case-af56ec008c460"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 128x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L412)

<a id="case-152bb2c4a23d1"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L373)

<a id="case-ce097b4a349f4"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 256x128x16_128x64x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L373)

<a id="case-c941b4896dd4d"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L451)

<a id="case-ea36b828575d1"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 256x256x16_64x128x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L451)

<a id="case-16e5a17e7f7a1"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L295)

<a id="case-44a0b50f41d35"></a> **`SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4, 64x64x16_32x32x16`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L295)

<a id="case-99a0712b4e6e1"></a> **`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L133)

<a id="case-48875c437a08a"></a> **`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L133)

<a id="case-909696c253f0e"></a> **`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L241)

<a id="case-8272fad60e833"></a> **`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_f32_align1_align4, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_tf32n_f32n_tensor_op_f32_rs_sm80.cu#L241)

<a id="case-6a87d8744c91d"></a> **`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L133)

<a id="case-7419badfd6aa8"></a> **`SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align1, 64x128x32_32x64x32`**。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L133)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
