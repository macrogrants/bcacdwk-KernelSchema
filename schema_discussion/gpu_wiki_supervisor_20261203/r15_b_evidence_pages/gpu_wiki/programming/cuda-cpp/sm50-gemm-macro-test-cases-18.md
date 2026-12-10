# SM50 gemm · 测试驱动与形状（18）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-5d7376780f2025"></a> **`SM50_device_igemm_tn, 64x64x8_16x32x1_4x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L1257)

<a id="test-636a020982eaa5"></a> **`SM50_device_igemm_tn, 64x64x8_32x16x1_4x4_8x4_2x4`**。模板实例中的 M/N/K 形状为 64×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L1077)

<a id="test-04fe917720dd74"></a> **`SM50_device_igemm_tn, 64x64x8_32x16x1_4x4_8x4_2x4`**。模板实例中的 M/N/K 形状为 64×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L1077)

<a id="test-1f3a612066e1da"></a> **`SM50_device_igemm_tn, 64x64x8_32x32x1_8x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L807)

<a id="test-e191b0585667b4"></a> **`SM50_device_igemm_tn, 64x64x8_32x32x1_8x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L807)

<a id="test-18ae19b8cf0451"></a> **`SM50_device_igemm_tn, 64x64x8_32x64x1_8x8_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L567)

<a id="test-4a8e563618e69f"></a> **`SM50_device_igemm_tn, 64x64x8_32x64x1_8x8_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L567)

<a id="test-8913ddb3bf3337"></a> **`SM50_device_igemm_tn, 64x64x8_64x32x1_8x8_8x4_1x2`**。模板实例中的 M/N/K 形状为 64×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L477)

<a id="test-00475f9e626555"></a> **`SM50_device_igemm_tn, 64x64x8_64x32x1_8x8_8x4_1x2`**。模板实例中的 M/N/K 形状为 64×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L477)

<a id="test-868dc937b5c386"></a> **`SM50_device_igemm_tn, 8x32x8_8x16x1_2x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L237)

<a id="test-e24b13236d86fe"></a> **`SM50_device_igemm_tn, 8x32x8_8x16x1_2x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L237)

<a id="test-f820d4b4268fbd"></a> **`SM50_device_igemm_tn, 8x32x8_8x32x1_2x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L57)

<a id="test-eec60d0846637a"></a> **`SM50_device_igemm_tn, 8x32x8_8x32x1_2x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L57)

<a id="test-be5427ccd7fb8d"></a> **`SM50_device_igemm_tn, 8x64x8_8x32x1_2x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L267)

<a id="test-fb0b4d84df252d"></a> **`SM50_device_igemm_tn, 8x64x8_8x32x1_2x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tn_sm50.cu#L267)

<a id="test-c512f1f39084ca"></a> **`SM50_device_igemm_tt, 128x128x8_32x32x1_8x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 128×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1677)

<a id="test-a2d2e04d26ede9"></a> **`SM50_device_igemm_tt, 128x128x8_32x32x1_8x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 128×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1677)

<a id="test-1a92429ae24c60"></a> **`SM50_device_igemm_tt, 128x128x8_32x64x1_8x8_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1377)

<a id="test-9b94cf2fd6bcc2"></a> **`SM50_device_igemm_tt, 128x128x8_32x64x1_8x8_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1377)

<a id="test-a3f112c8d78081"></a> **`SM50_device_igemm_tt, 128x128x8_64x32x1_8x8_8x4_2x4`**。模板实例中的 M/N/K 形状为 128×128×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1197)

<a id="test-6cfd27a2a4376f"></a> **`SM50_device_igemm_tt, 128x128x8_64x32x1_8x8_8x4_2x4`**。模板实例中的 M/N/K 形状为 128×128×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1197)

<a id="test-80b2937b1cc0cc"></a> **`SM50_device_igemm_tt, 128x32x8_32x16x1_4x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 128×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1317)

<a id="test-05abcf42fa5469"></a> **`SM50_device_igemm_tt, 128x32x8_32x16x1_4x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 128×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1317)

<a id="test-35f7b39ac2d081"></a> **`SM50_device_igemm_tt, 128x32x8_64x16x1_8x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L867)

<a id="test-68f8aaed8236f6"></a> **`SM50_device_igemm_tt, 128x32x8_64x16x1_8x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L867)

<a id="test-0c6d4cf62a2266"></a> **`SM50_device_igemm_tt, 128x32x8_64x32x1_8x8_8x4_2x1`**。模板实例中的 M/N/K 形状为 128×32×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L597)

<a id="test-1f01a6e1df9b99"></a> **`SM50_device_igemm_tt, 128x32x8_64x32x1_8x8_8x4_2x1`**。模板实例中的 M/N/K 形状为 128×32×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L597)

<a id="test-d094535b9401aa"></a> **`SM50_device_igemm_tt, 128x64x8_32x16x1_4x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1647)

<a id="test-b0d02c35072cab"></a> **`SM50_device_igemm_tt, 128x64x8_32x16x1_4x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1647)

<a id="test-477c2cdfe4cae8"></a> **`SM50_device_igemm_tt, 128x64x8_32x32x1_8x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1347)

<a id="test-99dbde6388ecab"></a> **`SM50_device_igemm_tt, 128x64x8_32x32x1_8x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1347)

<a id="test-cf5d08009a5530"></a> **`SM50_device_igemm_tt, 128x64x8_64x32x1_8x8_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L897)

<a id="test-a6816f7e90bdb0"></a> **`SM50_device_igemm_tt, 128x64x8_64x32x1_8x8_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L897)

<a id="test-fc669e8320a876"></a> **`SM50_device_igemm_tt, 16x128x16_8x32x1_2x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×128×16, 8×32×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L957)

<a id="test-7ad527f94bd811"></a> **`SM50_device_igemm_tt, 16x128x16_8x32x1_2x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×128×16, 8×32×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L957)

<a id="test-67e7f399a21bbf"></a> **`SM50_device_igemm_tt, 16x128x8_16x64x1_4x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L357)

<a id="test-838968c0641113"></a> **`SM50_device_igemm_tt, 16x128x8_16x64x1_4x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L357)

<a id="test-7f322fe9c09222"></a> **`SM50_device_igemm_tt, 16x32x8_16x16x1_4x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L297)

<a id="test-f3973d3502743d"></a> **`SM50_device_igemm_tt, 16x32x8_16x16x1_4x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L297)

<a id="test-d72303082ad08a"></a> **`SM50_device_igemm_tt, 16x32x8_16x32x1_4x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L87)

<a id="test-eac9dc6dc2eb3f"></a> **`SM50_device_igemm_tt, 16x32x8_16x32x1_4x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L87)

<a id="test-3f1a1ed90a98e1"></a> **`SM50_device_igemm_tt, 16x32x8_8x16x1_2x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L627)

<a id="test-b85a3711acbad4"></a> **`SM50_device_igemm_tt, 16x32x8_8x16x1_2x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L627)

<a id="test-9b71d5e72ecd96"></a> **`SM50_device_igemm_tt, 16x64x16_8x16x1_2x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L927)

<a id="test-bf9243027b296c"></a> **`SM50_device_igemm_tt, 16x64x16_8x16x1_2x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L927)

<a id="test-1c4921febd4f31"></a> **`SM50_device_igemm_tt, 16x64x8_16x32x1_4x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L327)

<a id="test-2fb241c18603ff"></a> **`SM50_device_igemm_tt, 16x64x8_16x32x1_4x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L327)

<a id="test-ad874deea8682a"></a> **`SM50_device_igemm_tt, 16x64x8_16x64x1_4x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L117)

<a id="test-f11ed6773989aa"></a> **`SM50_device_igemm_tt, 16x64x8_16x64x1_4x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L117)

<a id="test-17dbbc8c7d48e2"></a> **`SM50_device_igemm_tt, 16x64x8_8x32x1_2x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L657)

<a id="test-cf0ae08ce135ac"></a> **`SM50_device_igemm_tt, 16x64x8_8x32x1_2x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L657)

<a id="test-cfda2890190ea8"></a> **`SM50_device_igemm_tt, 256x32x8_64x16x1_8x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1407)

<a id="test-d54ee121f860e9"></a> **`SM50_device_igemm_tt, 256x32x8_64x16x1_8x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1407)

<a id="test-0b6cccd7a9b1b5"></a> **`SM50_device_igemm_tt, 256x64x8_64x16x1_8x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 256×64×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1707)

<a id="test-eb77a8caeaa5a9"></a> **`SM50_device_igemm_tt, 256x64x8_64x16x1_8x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 256×64×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1707)

<a id="test-534e42a0bb6f53"></a> **`SM50_device_igemm_tt, 256x64x8_64x32x1_8x8_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1437)

<a id="test-0e371ecf20902f"></a> **`SM50_device_igemm_tt, 256x64x8_64x32x1_8x8_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1437)

<a id="test-6fec72ada2f8a2"></a> **`SM50_device_igemm_tt, 32x128x16_8x32x1_2x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 32×128×16, 8×32×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1497)

<a id="test-97880815008514"></a> **`SM50_device_igemm_tt, 32x128x16_8x32x1_2x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 32×128×16, 8×32×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1497)

<a id="test-5d20216501bc30"></a> **`SM50_device_igemm_tt, 32x128x8_16x32x1_4x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1047)

<a id="test-d27f64930508bb"></a> **`SM50_device_igemm_tt, 32x128x8_16x32x1_4x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1047)

<a id="test-610d94b8f69aa4"></a> **`SM50_device_igemm_tt, 32x128x8_16x64x1_4x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L747)

<a id="test-b935c88007e0c3"></a> **`SM50_device_igemm_tt, 32x128x8_16x64x1_4x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L747)

<a id="test-0048bdb4598852"></a> **`SM50_device_igemm_tt, 32x128x8_32x64x1_8x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L447)

<a id="test-2e30cbc8b99999"></a> **`SM50_device_igemm_tt, 32x128x8_32x64x1_8x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L447)

<a id="test-445f65a8826070"></a> **`SM50_device_igemm_tt, 32x256x8_16x64x1_4x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1077)

<a id="test-681cc77a5bde88"></a> **`SM50_device_igemm_tt, 32x256x8_16x64x1_4x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1077)

<a id="test-215922bb8a78ce"></a> **`SM50_device_igemm_tt, 32x32x8_16x16x1_4x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L687)

<a id="test-bbfa8a7e76f37b"></a> **`SM50_device_igemm_tt, 32x32x8_16x16x1_4x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L687)

<a id="test-cb8aab800a088e"></a> **`SM50_device_igemm_tt, 32x32x8_16x32x1_4x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 32×32×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L507)

<a id="test-8f745df9e72aca"></a> **`SM50_device_igemm_tt, 32x32x8_16x32x1_4x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 32×32×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L507)

<a id="test-fe426959f34d2d"></a> **`SM50_device_igemm_tt, 32x32x8_16x8x1_2x2_8x4_2x4`**。模板实例中的 M/N/K 形状为 32×32×8, 16×8×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L987)

<a id="test-b620d0c3e8b881"></a> **`SM50_device_igemm_tt, 32x32x8_16x8x1_2x2_8x4_2x4`**。模板实例中的 M/N/K 形状为 32×32×8, 16×8×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L987)

<a id="test-84946a769d9011"></a> **`SM50_device_igemm_tt, 32x32x8_32x16x1_4x4_8x4_1x2`**。模板实例中的 M/N/K 形状为 32×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L387)

<a id="test-005ba984b149b5"></a> **`SM50_device_igemm_tt, 32x32x8_32x16x1_4x4_8x4_1x2`**。模板实例中的 M/N/K 形状为 32×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L387)

<a id="test-6905542c0481d7"></a> **`SM50_device_igemm_tt, 32x32x8_32x32x1_8x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L147)

<a id="test-a2f3a73113da17"></a> **`SM50_device_igemm_tt, 32x32x8_32x32x1_8x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L147)

<a id="test-6c5395d2547f71"></a> **`SM50_device_igemm_tt, 32x32x8_8x16x1_2x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 32×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1227)

<a id="test-cd53a9c617403a"></a> **`SM50_device_igemm_tt, 32x32x8_8x16x1_2x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 32×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1227)

<a id="test-c2704fc14d4859"></a> **`SM50_device_igemm_tt, 32x64x16_8x16x1_2x2_4x8_4x4`**。模板实例中的 M/N/K 形状为 32×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1467)

<a id="test-4632b431239d57"></a> **`SM50_device_igemm_tt, 32x64x16_8x16x1_2x2_4x8_4x4`**。模板实例中的 M/N/K 形状为 32×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1467)

<a id="test-a6d38be9a556c2"></a> **`SM50_device_igemm_tt, 32x64x8_16x16x1_4x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1017)

<a id="test-277ac9e4c3980e"></a> **`SM50_device_igemm_tt, 32x64x8_16x16x1_4x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L1017)

<a id="test-14d8771ba85a8e"></a> **`SM50_device_igemm_tt, 32x64x8_16x32x1_4x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L717)

<a id="test-66a148c78a38f3"></a> **`SM50_device_igemm_tt, 32x64x8_16x32x1_4x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_tt_sm50.cu#L717)

[返回SM50 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
