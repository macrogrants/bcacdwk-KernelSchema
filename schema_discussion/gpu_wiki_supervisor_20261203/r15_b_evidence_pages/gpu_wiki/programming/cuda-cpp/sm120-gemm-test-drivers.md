# SM120 gemm · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-281b58b97df86b"></a> **`SM120_Device_Sparse_BlockScaled_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L236)

<a id="test-0452707b4c4df8"></a> **`SM120_Device_Sparse_BlockScaled_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L236)

<a id="test-58284a47770c74"></a> **`SM120_Device_Sparse_BlockScaled_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L173)

<a id="test-d7df0a93ecad41"></a> **`SM120_Device_Sparse_BlockScaled_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L117)

<a id="test-e76db61cc87288"></a> **`SM120_Device_Sparse_BlockScaled_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8_f6_f32_tensor_op.cu#L117)

<a id="test-5fc65c91e77197"></a> **`SM120_Device_Sparse_BlockScaled_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L173)

<a id="test-ad012bd5c0add3"></a> **`SM120_Device_Sparse_BlockScaled_VS32_Gemm_e2m1t_e2m1n_f32n_tensorop_op_f32, 128x128x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L241)

<a id="test-ddf2bd2b438882"></a> **`SM120_Device_Sparse_BlockScaled_VS32_Gemm_e2m1t_e2m1n_f32n_tensorop_op_f32, 128x128x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L241)

<a id="test-e3439c9b685acb"></a> **`SM120_Device_Sparse_BlockScaled_VS64_Gemm_e2m1t_e2m1n_f32n_tensorop_op_f32, 128x128x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L246)

<a id="test-e6f48d60db67de"></a> **`SM120_Device_Sparse_BlockScaled_VS64_Gemm_e2m1t_e2m1n_f32n_tensorop_op_f32, 128x128x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op.cu#L246)

<a id="test-a420413c08c4ae"></a> **`SM120_Device_Sparse_BlockedScalar_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L116)

<a id="test-e7982ad0f991bd"></a> **`SM120_Device_Sparse_BlockedScalar_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f6_f4_f32_tensor_op.cu#L116)

<a id="test-1c1599d419263c"></a> **`SM120_Device_Sparse_Gemm_fe2m1t_fe2m1n_f16n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L114)

<a id="test-fe652a1bb0350a"></a> **`SM120_Device_Sparse_Gemm_fe2m1t_fe2m1n_f16n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f16_tensor_op.cu#L114)

<a id="test-e54b8eeb72d237"></a> **`SM120_Device_Sparse_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L113)

<a id="test-95fa42db70f29f"></a> **`SM120_Device_Sparse_Gemm_fe2m1t_fe2m1n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op.cu#L113)

<a id="test-38b3cf55bb9fc9"></a> **`SM120_Device_Sparse_Gemm_fe2m1t_fe2m1n_fe2m1t_tensor_op_f32, 128x128x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L133)

<a id="test-caa2f4139206c7"></a> **`SM120_Device_Sparse_Gemm_fe2m1t_fe2m1n_fe2m1t_tensor_op_f32, 128x128x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4t_f4n_f4t_tensor_op.cu#L133)

<a id="test-e0121d5dc9dfb9"></a> **`SM120_Device_Sparse_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L114)

<a id="test-720f9a799d576d"></a> **`SM120_Device_Sparse_Gemm_fe2m3t_fe2m1n_f16n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f16_tensor_op.cu#L114)

<a id="test-2156179f3a6eb4"></a> **`SM120_Device_Sparse_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L113)

<a id="test-e87882ac89531d"></a> **`SM120_Device_Sparse_Gemm_fe2m3t_fe2m1n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f6_f4_f32_tensor_op.cu#L113)

<a id="test-409bda97d189a6"></a> **`SM120_Device_Sparse_Gemm_fe4m3t_fe4m3n_fe4m3t_tensor_op_f32, 128x128x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L152)

<a id="test-25c83933c1f1cc"></a> **`SM120_Device_Sparse_Gemm_fe4m3t_fe4m3n_fe4m3t_tensor_op_f32, 128x128x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f8t_f8n_f8t_tensor_op.cu#L152)

<a id="test-ff45a18170f752"></a> **`SM120_Device_Sparse_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L168)

<a id="test-1dc9d0462a1b5e"></a> **`SM120_Device_Sparse_Gemm_fe5m2t_fe2m3n_f32n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f32_tensor_op.cu#L168)

<a id="test-8077c87339144e"></a> **`SM120_Device_Sparse_Gemm_fe5m2t_fe3m2n_f16n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L113)

<a id="test-1e1ed34f0e7d07"></a> **`SM120_Device_Sparse_Gemm_fe5m2t_fe3m2n_f16n_tensor_op_f32, 128x64x256`**。以 `test::gemm::device::TestSmall` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f8_f6_f16_tensor_op.cu#L113)

[返回SM120 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-45f4bbf4a)
