# SM50 gemm · 测试驱动与形状（13）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-95b674369efeba"></a> **`SM50_device_hgemm_tt, 16x32x8_16x16x1_4x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L387)

<a id="test-e90dc8b7180872"></a> **`SM50_device_hgemm_tt, 16x32x8_16x16x1_4x2_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L387)

<a id="test-b3861096584603"></a> **`SM50_device_hgemm_tt, 16x32x8_16x32x1_4x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L87)

<a id="test-41a4e464629f53"></a> **`SM50_device_hgemm_tt, 16x32x8_16x32x1_4x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L87)

<a id="test-880749b0b685b0"></a> **`SM50_device_hgemm_tt, 16x32x8_8x16x1_2x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L837)

<a id="test-a982fa94fcf1cd"></a> **`SM50_device_hgemm_tt, 16x32x8_8x16x1_2x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L837)

<a id="test-430fec06505abb"></a> **`SM50_device_hgemm_tt, 16x64x16_8x16x1_2x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1227)

<a id="test-451592c586cc04"></a> **`SM50_device_hgemm_tt, 16x64x16_8x16x1_2x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 16×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1227)

<a id="test-b91ed70d74207c"></a> **`SM50_device_hgemm_tt, 16x64x8_16x32x1_4x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L417)

<a id="test-e0d3b12c2552bd"></a> **`SM50_device_hgemm_tt, 16x64x8_16x32x1_4x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 16×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L417)

<a id="test-718dddd11eef2f"></a> **`SM50_device_hgemm_tt, 16x64x8_16x64x1_4x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L117)

<a id="test-79b165b662b007"></a> **`SM50_device_hgemm_tt, 16x64x8_16x64x1_4x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L117)

<a id="test-36afcbc990e226"></a> **`SM50_device_hgemm_tt, 16x64x8_8x32x1_2x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L867)

<a id="test-4a131ff8a6b23b"></a> **`SM50_device_hgemm_tt, 16x64x8_8x32x1_2x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 16×64×8, 8×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L867)

<a id="test-26633d00ba4014"></a> **`SM50_device_hgemm_tt, 256x128x8_64x32x1_8x8_8x4_4x4`**。模板实例中的 M/N/K 形状为 256×128×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2157)

<a id="test-45a0a0e0614c73"></a> **`SM50_device_hgemm_tt, 256x128x8_64x32x1_8x8_8x4_4x4`**。模板实例中的 M/N/K 形状为 256×128×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2157)

<a id="test-dddc6a425b3b6a"></a> **`SM50_device_hgemm_tt, 256x128x8_64x64x1_16x8_4x8_4x2`**。模板实例中的 M/N/K 形状为 256×128×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1797)

<a id="test-9e29ec4cddc491"></a> **`SM50_device_hgemm_tt, 256x128x8_64x64x1_16x8_4x8_4x2`**。模板实例中的 M/N/K 形状为 256×128×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1797)

<a id="test-d8cf4dcc226d07"></a> **`SM50_device_hgemm_tt, 256x32x8_128x32x1_16x8_8x4_2x1`**。模板实例中的 M/N/K 形状为 256×32×8, 128×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L807)

<a id="test-08cda4fbd70388"></a> **`SM50_device_hgemm_tt, 256x32x8_128x32x1_16x8_8x4_2x1`**。模板实例中的 M/N/K 形状为 256×32×8, 128×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L807)

<a id="test-e86541872ff233"></a> **`SM50_device_hgemm_tt, 256x32x8_64x16x1_8x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1737)

<a id="test-188ac94b2ac0eb"></a> **`SM50_device_hgemm_tt, 256x32x8_64x16x1_8x4_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×32×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1737)

<a id="test-28d76e4c906185"></a> **`SM50_device_hgemm_tt, 256x64x8_128x32x1_16x8_8x4_2x2`**。模板实例中的 M/N/K 形状为 256×64×8, 128×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1197)

<a id="test-2a728074769aca"></a> **`SM50_device_hgemm_tt, 256x64x8_128x32x1_16x8_8x4_2x2`**。模板实例中的 M/N/K 形状为 256×64×8, 128×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1197)

<a id="test-ad3e30c50402df"></a> **`SM50_device_hgemm_tt, 256x64x8_64x16x1_8x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 256×64×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2127)

<a id="test-cdba2bb7e04841"></a> **`SM50_device_hgemm_tt, 256x64x8_64x16x1_8x4_8x4_4x4`**。模板实例中的 M/N/K 形状为 256×64×8, 64×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L2127)

<a id="test-832c64ed6233f2"></a> **`SM50_device_hgemm_tt, 256x64x8_64x32x1_8x8_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1767)

<a id="test-db086acc19106e"></a> **`SM50_device_hgemm_tt, 256x64x8_64x32x1_8x8_8x4_4x2`**。模板实例中的 M/N/K 形状为 256×64×8, 64×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1767)

<a id="test-b0f0146c5176ac"></a> **`SM50_device_hgemm_tt, 32x128x16_8x32x1_2x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 32×128×16, 8×32×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1857)

<a id="test-8f0746b0ea8153"></a> **`SM50_device_hgemm_tt, 32x128x16_8x32x1_2x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 32×128×16, 8×32×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1857)

<a id="test-40e92228675ebe"></a> **`SM50_device_hgemm_tt, 32x128x8_16x32x1_4x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1347)

<a id="test-31bbd1429d8a36"></a> **`SM50_device_hgemm_tt, 32x128x8_16x32x1_4x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1347)

<a id="test-612e4e9dc10acd"></a> **`SM50_device_hgemm_tt, 32x128x8_16x64x1_4x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L957)

<a id="test-7f5df4d6498168"></a> **`SM50_device_hgemm_tt, 32x128x8_16x64x1_4x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×128×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L957)

<a id="test-4bd051a8eed396"></a> **`SM50_device_hgemm_tt, 32x128x8_32x128x1_8x16_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×128×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L207)

<a id="test-51526bd6fa8e8d"></a> **`SM50_device_hgemm_tt, 32x128x8_32x128x1_8x16_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×128×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L207)

<a id="test-f1c53cf3fb5e6e"></a> **`SM50_device_hgemm_tt, 32x128x8_32x64x1_8x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L537)

<a id="test-c92f7d9a956c47"></a> **`SM50_device_hgemm_tt, 32x128x8_32x64x1_8x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L537)

<a id="test-58bfdcba7886d9"></a> **`SM50_device_hgemm_tt, 32x256x8_16x64x1_4x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1377)

<a id="test-d3174e3a70acbc"></a> **`SM50_device_hgemm_tt, 32x256x8_16x64x1_4x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1377)

<a id="test-bff0dd47520473"></a> **`SM50_device_hgemm_tt, 32x256x8_32x128x1_8x16_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×256×8, 32×128×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L567)

<a id="test-b8805141a411e4"></a> **`SM50_device_hgemm_tt, 32x256x8_32x128x1_8x16_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×256×8, 32×128×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L567)

<a id="test-12ea5e557cc17d"></a> **`SM50_device_hgemm_tt, 32x32x8_16x16x1_4x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L897)

<a id="test-c31df59db75bdd"></a> **`SM50_device_hgemm_tt, 32x32x8_16x16x1_4x2_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L897)

<a id="test-aeb03a68881500"></a> **`SM50_device_hgemm_tt, 32x32x8_16x32x1_4x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 32×32×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L657)

<a id="test-f516a1015fbfb4"></a> **`SM50_device_hgemm_tt, 32x32x8_16x32x1_4x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 32×32×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L657)

<a id="test-ab848f7cbb3464"></a> **`SM50_device_hgemm_tt, 32x32x8_16x8x1_2x2_8x4_2x4`**。模板实例中的 M/N/K 形状为 32×32×8, 16×8×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1287)

<a id="test-d71872136e936d"></a> **`SM50_device_hgemm_tt, 32x32x8_16x8x1_2x2_8x4_2x4`**。模板实例中的 M/N/K 形状为 32×32×8, 16×8×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1287)

<a id="test-6a19210179625e"></a> **`SM50_device_hgemm_tt, 32x32x8_32x16x1_4x4_8x4_1x2`**。模板实例中的 M/N/K 形状为 32×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L477)

<a id="test-004503ac4d7772"></a> **`SM50_device_hgemm_tt, 32x32x8_32x16x1_4x4_8x4_1x2`**。模板实例中的 M/N/K 形状为 32×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L477)

<a id="test-73e1c41bf04cb6"></a> **`SM50_device_hgemm_tt, 32x32x8_32x32x1_8x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L147)

<a id="test-5aff3244ce3d0f"></a> **`SM50_device_hgemm_tt, 32x32x8_32x32x1_8x4_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L147)

<a id="test-6b74f2046f4435"></a> **`SM50_device_hgemm_tt, 32x32x8_8x16x1_2x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 32×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1557)

<a id="test-ad24349fa1d0e1"></a> **`SM50_device_hgemm_tt, 32x32x8_8x16x1_2x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 32×32×8, 8×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1557)

<a id="test-3beaafd7df2369"></a> **`SM50_device_hgemm_tt, 32x64x16_8x16x1_2x2_4x8_4x4`**。模板实例中的 M/N/K 形状为 32×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1827)

<a id="test-83c8c8ef46deda"></a> **`SM50_device_hgemm_tt, 32x64x16_8x16x1_2x2_4x8_4x4`**。模板实例中的 M/N/K 形状为 32×64×16, 8×16×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1827)

<a id="test-51548349b92045"></a> **`SM50_device_hgemm_tt, 32x64x8_16x16x1_4x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1317)

<a id="test-e1e097dd7e3743"></a> **`SM50_device_hgemm_tt, 32x64x8_16x16x1_4x2_4x8_2x4`**。模板实例中的 M/N/K 形状为 32×64×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1317)

<a id="test-1d2663a2edd11e"></a> **`SM50_device_hgemm_tt, 32x64x8_16x32x1_4x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L927)

<a id="test-d5a4ee19e10807"></a> **`SM50_device_hgemm_tt, 32x64x8_16x32x1_4x4_4x8_2x2`**。模板实例中的 M/N/K 形状为 32×64×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L927)

<a id="test-40d5c2497099a8"></a> **`SM50_device_hgemm_tt, 32x64x8_32x32x1_8x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L507)

<a id="test-cf7ab98bf75a19"></a> **`SM50_device_hgemm_tt, 32x64x8_32x32x1_8x4_4x8_1x2`**。模板实例中的 M/N/K 形状为 32×64×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L507)

<a id="test-9b167756d8e57f"></a> **`SM50_device_hgemm_tt, 32x64x8_32x64x1_8x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L177)

<a id="test-483276591b38f1"></a> **`SM50_device_hgemm_tt, 32x64x8_32x64x1_8x8_4x8_1x1`**。模板实例中的 M/N/K 形状为 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L177)

<a id="test-df69cd8708df51"></a> **`SM50_device_hgemm_tt, 64x128x8_16x32x1_4x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1947)

<a id="test-48e240ad3ed0d3"></a> **`SM50_device_hgemm_tt, 64x128x8_16x32x1_4x4_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×128×8, 16×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1947)

<a id="test-f98f0cdc7ab35b"></a> **`SM50_device_hgemm_tt, 64x128x8_32x32x1_8x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 64×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1437)

<a id="test-4eaffa01efbad5"></a> **`SM50_device_hgemm_tt, 64x128x8_32x32x1_8x4_4x8_2x4`**。模板实例中的 M/N/K 形状为 64×128×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1437)

<a id="test-ae7d7ea0b2215e"></a> **`SM50_device_hgemm_tt, 64x128x8_32x64x1_8x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1047)

<a id="test-f1721e009884b4"></a> **`SM50_device_hgemm_tt, 64x128x8_32x64x1_8x8_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×128×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1047)

<a id="test-808123bf5c717f"></a> **`SM50_device_hgemm_tt, 64x128x8_64x64x1_16x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 64×128×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L627)

<a id="test-306bef4f053772"></a> **`SM50_device_hgemm_tt, 64x128x8_64x64x1_16x8_4x8_1x2`**。模板实例中的 M/N/K 形状为 64×128×8, 64×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L627)

<a id="test-a92af56ce79f8b"></a> **`SM50_device_hgemm_tt, 64x256x8_16x64x1_4x8_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1977)

<a id="test-71f18b5481ffa2"></a> **`SM50_device_hgemm_tt, 64x256x8_16x64x1_4x8_4x8_4x4`**。模板实例中的 M/N/K 形状为 64×256×8, 16×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1977)

<a id="test-05b3757f941d6d"></a> **`SM50_device_hgemm_tt, 64x256x8_32x128x1_8x16_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×256×8, 32×128×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1077)

<a id="test-8b0987ceb485fb"></a> **`SM50_device_hgemm_tt, 64x256x8_32x128x1_8x16_4x8_2x2`**。模板实例中的 M/N/K 形状为 64×256×8, 32×128×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1077)

<a id="test-3f78ed9fe1ec8b"></a> **`SM50_device_hgemm_tt, 64x256x8_32x64x1_8x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 64×256×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1467)

<a id="test-530bcb5795976d"></a> **`SM50_device_hgemm_tt, 64x256x8_32x64x1_8x8_4x8_2x4`**。模板实例中的 M/N/K 形状为 64×256×8, 32×64×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1467)

<a id="test-9d7d7f22222e54"></a> **`SM50_device_hgemm_tt, 64x32x16_16x8x1_2x2_8x4_4x4`**。模板实例中的 M/N/K 形状为 64×32×16, 16×8×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1887)

<a id="test-b90e5563de0012"></a> **`SM50_device_hgemm_tt, 64x32x16_16x8x1_2x2_8x4_4x4`**。模板实例中的 M/N/K 形状为 64×32×16, 16×8×16, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1887)

<a id="test-71361af6e014fd"></a> **`SM50_device_hgemm_tt, 64x32x8_16x16x1_4x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1587)

<a id="test-298b5e24c822a6"></a> **`SM50_device_hgemm_tt, 64x32x8_16x16x1_4x2_4x8_4x2`**。模板实例中的 M/N/K 形状为 64×32×8, 16×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L1587)

<a id="test-5457748cfa1785"></a> **`SM50_device_hgemm_tt, 64x32x8_32x16x1_4x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 64×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L987)

<a id="test-17e8548f1957c5"></a> **`SM50_device_hgemm_tt, 64x32x8_32x16x1_4x4_8x4_2x2`**。模板实例中的 M/N/K 形状为 64×32×8, 32×16×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L987)

<a id="test-4b1d8e2244778f"></a> **`SM50_device_hgemm_tt, 64x32x8_32x32x1_8x4_4x8_2x1`**。模板实例中的 M/N/K 形状为 64×32×8, 32×32×8, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`；固定的参数 `kEpilogueElementsPerAccess`=`1`；以 `test::gemm::device::TestAllGemm` 驱动比较；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_hgemm_tt_sm50.cu#L687)

[返回SM50 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
