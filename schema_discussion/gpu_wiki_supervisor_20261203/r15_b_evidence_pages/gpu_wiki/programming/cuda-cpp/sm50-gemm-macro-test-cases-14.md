# SM50 gemm · 测试驱动与形状（14）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-ef41fd7f353967"></a> **`SM50_device_hgemm_tt, 64x32x8_32x32x1_8x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×32×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L687)

<a id="test-6fcc2175aa4f2a"></a> **`SM50_device_hgemm_tt, 64x32x8_64x32x1_8x8_8x4_1x1`**。模板实例中的 M/N/K 形状为 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L237)

<a id="test-f4562ec14ac220"></a> **`SM50_device_hgemm_tt, 64x32x8_64x32x1_8x8_8x4_1x1`**。模板实例中的 M/N/K 形状为 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L237)

<a id="test-bc53057b2b73e9"></a> **`SM50_device_hgemm_tt, 64x64x8_16x16x1_4x2_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1917)

<a id="test-e494e0728a0e06"></a> **`SM50_device_hgemm_tt, 64x64x8_16x16x1_4x2_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1917)

<a id="test-96390b7dad1e21"></a> **`SM50_device_hgemm_tt, 64x64x8_16x32x1_4x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1617)

<a id="test-66b5fac27bc83e"></a> **`SM50_device_hgemm_tt, 64x64x8_16x32x1_4x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1617)

<a id="test-ac4a06c4819102"></a> **`SM50_device_hgemm_tt, 64x64x8_32x16x1_4x4_8x4_2x4`**。模板实例中的 M/N/K 形状为 64×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1407)

<a id="test-4675bcb4358892"></a> **`SM50_device_hgemm_tt, 64x64x8_32x16x1_4x4_8x4_2x4`**。模板实例中的 M/N/K 形状为 64×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1407)

<a id="test-b24db1632b1a5c"></a> **`SM50_device_hgemm_tt, 64x64x8_32x32x1_8x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1017)

<a id="test-dc4856c08ea1c2"></a> **`SM50_device_hgemm_tt, 64x64x8_32x32x1_8x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1017)

<a id="test-56214320d28f98"></a> **`SM50_device_hgemm_tt, 64x64x8_32x64x1_8x8_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L717)

<a id="test-96c0793bb3ff94"></a> **`SM50_device_hgemm_tt, 64x64x8_32x64x1_8x8_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×64×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L717)

<a id="test-940be69022ba2c"></a> **`SM50_device_hgemm_tt, 64x64x8_64x32x1_8x8_8x4_1x2`**。模板实例中的 M/N/K 形状为 64×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L597)

<a id="test-5323b679ec3d62"></a> **`SM50_device_hgemm_tt, 64x64x8_64x32x1_8x8_8x4_1x2`**。模板实例中的 M/N/K 形状为 64×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L597)

<a id="test-358b5993db4669"></a> **`SM50_device_hgemm_tt, 64x64x8_64x64x1_16x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L267)

<a id="test-9a4d37fca5233d"></a> **`SM50_device_hgemm_tt, 64x64x8_64x64x1_16x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L267)

<a id="test-3d60e28acdaa59"></a> **`SM50_device_hgemm_tt, 8x32x8_8x16x1_2x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L327)

<a id="test-0cc5e19b419b05"></a> **`SM50_device_hgemm_tt, 8x32x8_8x16x1_2x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L327)

<a id="test-8a961536b9dc65"></a> **`SM50_device_hgemm_tt, 8x32x8_8x32x1_2x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L57)

<a id="test-58968cc09693c3"></a> **`SM50_device_hgemm_tt, 8x32x8_8x32x1_2x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L57)

<a id="test-b98402843195dd"></a> **`SM50_device_hgemm_tt, 8x64x8_8x32x1_2x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L357)

<a id="test-3f633a6f8a6697"></a> **`SM50_device_hgemm_tt, 8x64x8_8x32x1_2x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 8×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L357)

<a id="test-99b6cf5751dd36"></a> **`SM50_device_igemm_nn, 128x128x8_32x32x1_8x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 128×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1647)

<a id="test-bff644c6a84cfb"></a> **`SM50_device_igemm_nn, 128x128x8_32x32x1_8x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 128×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1647)

<a id="test-89e60b24575a20"></a> **`SM50_device_igemm_nn, 128x128x8_32x64x1_8x8_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1347)

<a id="test-12be152b8a051c"></a> **`SM50_device_igemm_nn, 128x128x8_32x64x1_8x8_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1347)

<a id="test-81de7aa19e65bb"></a> **`SM50_device_igemm_nn, 128x128x8_64x32x1_8x8_8x4_2x4`**。模板实例中的 M/N/K 形状为 128×128×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1167)

<a id="test-c15192cb82f722"></a> **`SM50_device_igemm_nn, 128x128x8_64x32x1_8x8_8x4_2x4`**。模板实例中的 M/N/K 形状为 128×128×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1167)

<a id="test-27ea1e6a9f4e34"></a> **`SM50_device_igemm_nn, 128x32x16_32x8x1_4x2_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×32×16, 32×8×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1587)

<a id="test-48aa9f7e68bac3"></a> **`SM50_device_igemm_nn, 128x32x16_32x8x1_4x2_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×32×16, 32×8×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1587)

<a id="test-6f27333d7170e7"></a> **`SM50_device_igemm_nn, 128x32x8_32x16x1_4x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 128×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1287)

<a id="test-cd1a807c9343d8"></a> **`SM50_device_igemm_nn, 128x32x8_32x16x1_4x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 128×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1287)

<a id="test-767e0e2415678b"></a> **`SM50_device_igemm_nn, 128x32x8_64x16x1_8x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L867)

<a id="test-d18123ddf5dcbd"></a> **`SM50_device_igemm_nn, 128x32x8_64x16x1_8x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L867)

<a id="test-e2d4839c45ca04"></a> **`SM50_device_igemm_nn, 128x32x8_64x32x1_8x8_8x4_2x1`**。模板实例中的 M/N/K 形状为 128×32×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L597)

<a id="test-b9b3c627198de1"></a> **`SM50_device_igemm_nn, 128x32x8_64x32x1_8x8_8x4_2x1`**。模板实例中的 M/N/K 形状为 128×32×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L597)

<a id="test-b0092d382791f4"></a> **`SM50_device_igemm_nn, 128x64x8_32x16x1_4x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1617)

<a id="test-6ed9b3247c8991"></a> **`SM50_device_igemm_nn, 128x64x8_32x16x1_4x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 128×64×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1617)

<a id="test-7a42d7fb74e052"></a> **`SM50_device_igemm_nn, 128x64x8_32x32x1_8x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1317)

<a id="test-245782a2585c03"></a> **`SM50_device_igemm_nn, 128x64x8_32x32x1_8x4_4x8_4x2`**。模板实例中的 M/N/K 形状为 128×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1317)

<a id="test-56f419714bf1be"></a> **`SM50_device_igemm_nn, 128x64x8_64x32x1_8x8_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L897)

<a id="test-b6f6d696ee552e"></a> **`SM50_device_igemm_nn, 128x64x8_64x32x1_8x8_8x4_2x2`**。模板实例中的 M/N/K 形状为 128×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L897)

<a id="test-53a59de10435a7"></a> **`SM50_device_igemm_nn, 16x128x8_16x64x1_4x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L357)

<a id="test-b198f323cf0f5c"></a> **`SM50_device_igemm_nn, 16x128x8_16x64x1_4x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L357)

<a id="test-1ffb8dc067ed32"></a> **`SM50_device_igemm_nn, 16x32x8_16x16x1_4x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L297)

<a id="test-8c6ddb264ceb0a"></a> **`SM50_device_igemm_nn, 16x32x8_16x16x1_4x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L297)

<a id="test-d755f70b521881"></a> **`SM50_device_igemm_nn, 16x32x8_16x32x1_4x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L87)

<a id="test-e3e78e11d0ef56"></a> **`SM50_device_igemm_nn, 16x32x8_16x32x1_4x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L87)

<a id="test-6735beb0c811a2"></a> **`SM50_device_igemm_nn, 16x32x8_8x16x1_2x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L627)

<a id="test-4b63ac0cf02692"></a> **`SM50_device_igemm_nn, 16x32x8_8x16x1_2x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L627)

<a id="test-a39e3b2e5288c2"></a> **`SM50_device_igemm_nn, 16x64x16_8x16x1_2x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L927)

<a id="test-ebf390886bdc8d"></a> **`SM50_device_igemm_nn, 16x64x16_8x16x1_2x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L927)

<a id="test-24e45b844c5c70"></a> **`SM50_device_igemm_nn, 16x64x8_16x32x1_4x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L327)

<a id="test-00065885f4f5de"></a> **`SM50_device_igemm_nn, 16x64x8_16x32x1_4x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L327)

<a id="test-43d189857f9b21"></a> **`SM50_device_igemm_nn, 16x64x8_16x64x1_4x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L117)

<a id="test-093884f2d82574"></a> **`SM50_device_igemm_nn, 16x64x8_16x64x1_4x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L117)

<a id="test-dd664700f01de2"></a> **`SM50_device_igemm_nn, 16x64x8_8x32x1_2x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L657)

<a id="test-6531622d6f77a3"></a> **`SM50_device_igemm_nn, 16x64x8_8x32x1_2x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L657)

<a id="test-26106a7ee4b560"></a> **`SM50_device_igemm_nn, 256x32x8_64x16x1_8x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1377)

<a id="test-cdd5b1c24a2bfe"></a> **`SM50_device_igemm_nn, 256x32x8_64x16x1_8x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1377)

<a id="test-ef3762a8d6b272"></a> **`SM50_device_igemm_nn, 256x64x8_64x16x1_8x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 256×64×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1677)

<a id="test-29fd2fcc107196"></a> **`SM50_device_igemm_nn, 256x64x8_64x16x1_8x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 256×64×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1677)

<a id="test-a3b6553fb076b4"></a> **`SM50_device_igemm_nn, 256x64x8_64x32x1_8x8_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1407)

<a id="test-6ace0188bff4c8"></a> **`SM50_device_igemm_nn, 256x64x8_64x32x1_8x8_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1407)

<a id="test-011ad61a5cc1c6"></a> **`SM50_device_igemm_nn, 32x128x8_16x32x1_4x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1017)

<a id="test-d02305fc32a157"></a> **`SM50_device_igemm_nn, 32x128x8_16x32x1_4x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1017)

<a id="test-26ed963d39f988"></a> **`SM50_device_igemm_nn, 32x128x8_16x64x1_4x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L747)

<a id="test-8a47bad12aaeeb"></a> **`SM50_device_igemm_nn, 32x128x8_16x64x1_4x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L747)

<a id="test-e18c5ef3795454"></a> **`SM50_device_igemm_nn, 32x128x8_32x64x1_8x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L447)

<a id="test-dc40c96a425f36"></a> **`SM50_device_igemm_nn, 32x128x8_32x64x1_8x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L447)

<a id="test-5edb6a07e44c98"></a> **`SM50_device_igemm_nn, 32x256x8_16x64x1_4x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1047)

<a id="test-2fe11fb315a839"></a> **`SM50_device_igemm_nn, 32x256x8_16x64x1_4x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1047)

<a id="test-6e16f091b3e3f6"></a> **`SM50_device_igemm_nn, 32x32x8_16x16x1_4x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L687)

<a id="test-d402d5768233b1"></a> **`SM50_device_igemm_nn, 32x32x8_16x16x1_4x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L687)

<a id="test-95385b57d78dd2"></a> **`SM50_device_igemm_nn, 32x32x8_16x32x1_4x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 32×32×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L507)

<a id="test-447ac576c81091"></a> **`SM50_device_igemm_nn, 32x32x8_16x32x1_4x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 32×32×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L507)

<a id="test-8d1b61af296b57"></a> **`SM50_device_igemm_nn, 32x32x8_16x8x1_2x2_8x4_2x4`**。模板实例中的 M/N/K 形状为 32×32×8, 16×8×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L957)

<a id="test-195d07f64a8c5c"></a> **`SM50_device_igemm_nn, 32x32x8_16x8x1_2x2_8x4_2x4`**。模板实例中的 M/N/K 形状为 32×32×8, 16×8×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L957)

<a id="test-08871b4dc03d97"></a> **`SM50_device_igemm_nn, 32x32x8_32x16x1_4x4_8x4_1x2`**。模板实例中的 M/N/K 形状为 32×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L387)

<a id="test-b7a0168ab08e72"></a> **`SM50_device_igemm_nn, 32x32x8_32x16x1_4x4_8x4_1x2`**。模板实例中的 M/N/K 形状为 32×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L387)

<a id="test-ddd74d86fc22cd"></a> **`SM50_device_igemm_nn, 32x32x8_32x32x1_8x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L147)

<a id="test-e1db260eeec788"></a> **`SM50_device_igemm_nn, 32x32x8_32x32x1_8x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L147)

<a id="test-546313e125a698"></a> **`SM50_device_igemm_nn, 32x32x8_8x16x1_2x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 32×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1197)

<a id="test-5e96da51bf6a32"></a> **`SM50_device_igemm_nn, 32x32x8_8x16x1_2x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 32×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_igemm_nn_sm50.cu#L1197)

[返回SM50 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
