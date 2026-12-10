# SM50 gemm · 测试驱动与形状（12）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-742e95c2a31ef7"></a> **`SM50_device_hgemm_tn, 32x64x8_16x16x1_4x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1317)

<a id="test-9da82be1b0021c"></a> **`SM50_device_hgemm_tn, 32x64x8_16x32x1_4x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L927)

<a id="test-d71c6b36a3df1a"></a> **`SM50_device_hgemm_tn, 32x64x8_16x32x1_4x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L927)

<a id="test-41104fc24cd4a4"></a> **`SM50_device_hgemm_tn, 32x64x8_32x32x1_8x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L507)

<a id="test-ec991e579c4361"></a> **`SM50_device_hgemm_tn, 32x64x8_32x32x1_8x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L507)

<a id="test-0bf11c09ab8ae1"></a> **`SM50_device_hgemm_tn, 32x64x8_32x64x1_8x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L177)

<a id="test-806159bf57ab5d"></a> **`SM50_device_hgemm_tn, 32x64x8_32x64x1_8x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L177)

<a id="test-a24510cdd62457"></a> **`SM50_device_hgemm_tn, 64x128x8_16x32x1_4x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1947)

<a id="test-ec5ddd0277dad5"></a> **`SM50_device_hgemm_tn, 64x128x8_16x32x1_4x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1947)

<a id="test-5bad9f4a81157a"></a> **`SM50_device_hgemm_tn, 64x128x8_32x32x1_8x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 64×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1437)

<a id="test-b55af08b57c0ad"></a> **`SM50_device_hgemm_tn, 64x128x8_32x32x1_8x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 64×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1437)

<a id="test-d5a378e25a51f6"></a> **`SM50_device_hgemm_tn, 64x128x8_32x64x1_8x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1047)

<a id="test-e6189884fb8737"></a> **`SM50_device_hgemm_tn, 64x128x8_32x64x1_8x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1047)

<a id="test-50fd55e68107c7"></a> **`SM50_device_hgemm_tn, 64x128x8_64x64x1_16x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 64×128×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L627)

<a id="test-f121bf8fb55ab3"></a> **`SM50_device_hgemm_tn, 64x128x8_64x64x1_16x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 64×128×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L627)

<a id="test-4c9fd5d28c0d0c"></a> **`SM50_device_hgemm_tn, 64x256x8_16x64x1_4x8_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1977)

<a id="test-ad1e864d820c3b"></a> **`SM50_device_hgemm_tn, 64x256x8_16x64x1_4x8_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1977)

<a id="test-c5c74468f093ce"></a> **`SM50_device_hgemm_tn, 64x256x8_32x128x1_8x16_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×256×8, 32×128×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1077)

<a id="test-9dbde6c964a002"></a> **`SM50_device_hgemm_tn, 64x256x8_32x128x1_8x16_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×256×8, 32×128×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1077)

<a id="test-241c23ed9d2f92"></a> **`SM50_device_hgemm_tn, 64x256x8_32x64x1_8x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 64×256×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1467)

<a id="test-9a694f8f5126ac"></a> **`SM50_device_hgemm_tn, 64x256x8_32x64x1_8x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 64×256×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1467)

<a id="test-8b015425eef215"></a> **`SM50_device_hgemm_tn, 64x32x16_16x8x1_2x2_8x4_4x4`**。模板实例中的 M/N/K 形状为 64×32×16, 16×8×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1887)

<a id="test-c6cbf6f36f7c12"></a> **`SM50_device_hgemm_tn, 64x32x16_16x8x1_2x2_8x4_4x4`**。模板实例中的 M/N/K 形状为 64×32×16, 16×8×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1887)

<a id="test-2a4d5606e7e56c"></a> **`SM50_device_hgemm_tn, 64x32x8_16x16x1_4x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1587)

<a id="test-d173ed0492b5a4"></a> **`SM50_device_hgemm_tn, 64x32x8_16x16x1_4x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1587)

<a id="test-205f4429aeceff"></a> **`SM50_device_hgemm_tn, 64x32x8_32x16x1_4x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 64×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L987)

<a id="test-ce1998c9a368e5"></a> **`SM50_device_hgemm_tn, 64x32x8_32x16x1_4x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 64×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L987)

<a id="test-7372f01bf87946"></a> **`SM50_device_hgemm_tn, 64x32x8_32x32x1_8x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×32×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L687)

<a id="test-71ba5ff44e6885"></a> **`SM50_device_hgemm_tn, 64x32x8_32x32x1_8x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×32×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L687)

<a id="test-40ae587e50d228"></a> **`SM50_device_hgemm_tn, 64x32x8_64x32x1_8x8_8x4_1x1`**。模板实例中的 M/N/K 形状为 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L237)

<a id="test-c6c71bf132dbae"></a> **`SM50_device_hgemm_tn, 64x32x8_64x32x1_8x8_8x4_1x1`**。模板实例中的 M/N/K 形状为 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L237)

<a id="test-d1393fb518750c"></a> **`SM50_device_hgemm_tn, 64x64x8_16x16x1_4x2_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1917)

<a id="test-532a04d131fcb9"></a> **`SM50_device_hgemm_tn, 64x64x8_16x16x1_4x2_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1917)

<a id="test-7d0ca53f387252"></a> **`SM50_device_hgemm_tn, 64x64x8_16x32x1_4x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1617)

<a id="test-705680ed76fd8d"></a> **`SM50_device_hgemm_tn, 64x64x8_16x32x1_4x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1617)

<a id="test-53d52a0e84ec1b"></a> **`SM50_device_hgemm_tn, 64x64x8_32x16x1_4x4_8x4_2x4`**。模板实例中的 M/N/K 形状为 64×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1407)

<a id="test-cc5898eaa109c5"></a> **`SM50_device_hgemm_tn, 64x64x8_32x16x1_4x4_8x4_2x4`**。模板实例中的 M/N/K 形状为 64×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1407)

<a id="test-cbe79940c1d8d4"></a> **`SM50_device_hgemm_tn, 64x64x8_32x32x1_8x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1017)

<a id="test-a2a58e4feb1f51"></a> **`SM50_device_hgemm_tn, 64x64x8_32x32x1_8x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L1017)

<a id="test-946f190efe2e11"></a> **`SM50_device_hgemm_tn, 64x64x8_32x64x1_8x8_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L717)

<a id="test-ae385ac500b3f7"></a> **`SM50_device_hgemm_tn, 64x64x8_32x64x1_8x8_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L717)

<a id="test-505b7982ef7233"></a> **`SM50_device_hgemm_tn, 64x64x8_64x32x1_8x8_8x4_1x2`**。模板实例中的 M/N/K 形状为 64×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L597)

<a id="test-785e6a4d1e47be"></a> **`SM50_device_hgemm_tn, 64x64x8_64x32x1_8x8_8x4_1x2`**。模板实例中的 M/N/K 形状为 64×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L597)

<a id="test-64155a622abcb6"></a> **`SM50_device_hgemm_tn, 64x64x8_64x64x1_16x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L267)

<a id="test-6b4992ae5292b2"></a> **`SM50_device_hgemm_tn, 64x64x8_64x64x1_16x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L267)

<a id="test-8af89c43eaa18f"></a> **`SM50_device_hgemm_tn, 8x32x8_8x16x1_2x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L327)

<a id="test-98dae1895e1394"></a> **`SM50_device_hgemm_tn, 8x32x8_8x16x1_2x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L327)

<a id="test-c6d0c522e49d79"></a> **`SM50_device_hgemm_tn, 8x32x8_8x32x1_2x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L57)

<a id="test-c0185ea143cf2d"></a> **`SM50_device_hgemm_tn, 8x32x8_8x32x1_2x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L57)

<a id="test-c7a34e507fdc3f"></a> **`SM50_device_hgemm_tn, 8x64x8_8x32x1_2x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L357)

<a id="test-1e01736c6d8334"></a> **`SM50_device_hgemm_tn, 8x64x8_8x32x1_2x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tn_sm50.cu#L357)

<a id="test-710659724905f3"></a> **`SM50_device_hgemm_tt, 128x128x8_32x32x1_8x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 128×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2067)

<a id="test-9314d499ba0d39"></a> **`SM50_device_hgemm_tt, 128x128x8_32x32x1_8x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 128×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2067)

<a id="test-4b73fa4f10fc1d"></a> **`SM50_device_hgemm_tt, 128x128x8_32x64x1_8x8_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1707)

<a id="test-adfb92b5932198"></a> **`SM50_device_hgemm_tt, 128x128x8_32x64x1_8x8_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1707)

<a id="test-ede4b55a911783"></a> **`SM50_device_hgemm_tt, 128x128x8_64x32x1_8x8_8x4_2x4`**。模板实例中的 M/N/K 形状为 128×128×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1497)

<a id="test-f867d05712a047"></a> **`SM50_device_hgemm_tt, 128x128x8_64x32x1_8x8_8x4_2x4`**。模板实例中的 M/N/K 形状为 128×128×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1497)

<a id="test-5760dbb80ecf33"></a> **`SM50_device_hgemm_tt, 128x128x8_64x64x1_16x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 128×128×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1167)

<a id="test-8603e0a091b7a4"></a> **`SM50_device_hgemm_tt, 128x128x8_64x64x1_16x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 128×128×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1167)

<a id="test-6f84da79d8e6ab"></a> **`SM50_device_hgemm_tt, 128x256x8_32x64x1_8x8_4x8_4x4`**。模板实例中的 M/N/K 形状为 128×256×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2097)

<a id="test-6168d295f8c6db"></a> **`SM50_device_hgemm_tt, 128x256x8_32x64x1_8x8_4x8_4x4`**。模板实例中的 M/N/K 形状为 128×256×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2097)

<a id="test-7d0174ce9b069b"></a> **`SM50_device_hgemm_tt, 128x256x8_64x64x1_16x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 128×256×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1527)

<a id="test-b3cdf24c79d7d1"></a> **`SM50_device_hgemm_tt, 128x256x8_64x64x1_16x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 128×256×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1527)

<a id="test-3604f2035c995b"></a> **`SM50_device_hgemm_tt, 128x32x16_32x8x1_4x2_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×32×16, 32×8×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2007)

<a id="test-764200f64d10ec"></a> **`SM50_device_hgemm_tt, 128x32x16_32x8x1_4x2_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×32×16, 32×8×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2007)

<a id="test-f4f6463e49c19e"></a> **`SM50_device_hgemm_tt, 128x32x8_128x32x1_16x8_8x4_1x1`**。模板实例中的 M/N/K 形状为 128×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L297)

<a id="test-e6d465d00ba5c9"></a> **`SM50_device_hgemm_tt, 128x32x8_128x32x1_16x8_8x4_1x1`**。模板实例中的 M/N/K 形状为 128×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L297)

<a id="test-f3c60ac613c1a1"></a> **`SM50_device_hgemm_tt, 128x32x8_32x16x1_4x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 128×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1647)

<a id="test-763fb45ffd8b76"></a> **`SM50_device_hgemm_tt, 128x32x8_32x16x1_4x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 128×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1647)

<a id="test-301882fe5cba7d"></a> **`SM50_device_hgemm_tt, 128x32x8_64x16x1_8x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1107)

<a id="test-e995803b1ae122"></a> **`SM50_device_hgemm_tt, 128x32x8_64x16x1_8x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1107)

<a id="test-37fd60445eb0d7"></a> **`SM50_device_hgemm_tt, 128x32x8_64x32x1_8x8_8x4_2x1`**。模板实例中的 M/N/K 形状为 128×32×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L747)

<a id="test-3386d3fdada0a5"></a> **`SM50_device_hgemm_tt, 128x32x8_64x32x1_8x8_8x4_2x1`**。模板实例中的 M/N/K 形状为 128×32×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L747)

<a id="test-a1be93253bc5e0"></a> **`SM50_device_hgemm_tt, 128x64x8_32x16x1_4x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2037)

<a id="test-30dddf9c95c10b"></a> **`SM50_device_hgemm_tt, 128x64x8_32x16x1_4x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2037)

<a id="test-1e3c08dfc5bbb6"></a> **`SM50_device_hgemm_tt, 128x64x8_32x32x1_8x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1677)

<a id="test-216d30f6186414"></a> **`SM50_device_hgemm_tt, 128x64x8_32x32x1_8x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1677)

<a id="test-d573d6fae28b5f"></a> **`SM50_device_hgemm_tt, 128x64x8_64x32x1_8x8_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1137)

<a id="test-aa56205f76ec44"></a> **`SM50_device_hgemm_tt, 128x64x8_64x32x1_8x8_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1137)

<a id="test-700bef21c92877"></a> **`SM50_device_hgemm_tt, 128x64x8_64x64x1_16x8_4x8_2x1`**。模板实例中的 M/N/K 形状为 128×64×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L777)

<a id="test-cac08389f559b3"></a> **`SM50_device_hgemm_tt, 128x64x8_64x64x1_16x8_4x8_2x1`**。模板实例中的 M/N/K 形状为 128×64×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L777)

<a id="test-d8db3b73011fa4"></a> **`SM50_device_hgemm_tt, 16x128x16_8x32x1_2x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×128×16, 8×32×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1257)

<a id="test-2062457f66c63b"></a> **`SM50_device_hgemm_tt, 16x128x16_8x32x1_2x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×128×16, 8×32×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1257)

<a id="test-4338504de235e2"></a> **`SM50_device_hgemm_tt, 16x128x8_16x64x1_4x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L447)

<a id="test-0dbcc7b33d0afb"></a> **`SM50_device_hgemm_tt, 16x128x8_16x64x1_4x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L447)

[返回SM50 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
