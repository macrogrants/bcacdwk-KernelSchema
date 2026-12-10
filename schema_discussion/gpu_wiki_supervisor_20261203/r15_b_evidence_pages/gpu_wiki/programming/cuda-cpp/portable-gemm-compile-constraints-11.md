# PORTABLE gemm · 编译时的形状与类型条件（11）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## gemm_sparse_universal_with_absmax · `GemmSparseUniversalWithAbsmax`

<a id="gate-79cb9db6ce6854db"></a> `LayoutC_`、`layout::RowMajor` 必须满足“类型相同”。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_universal_with_absmax.h#L142)

## gemm_testbed_3x · `::TestRuntimeDataTypeSmall`

<a id="gate-1e0b9fcf7d361be0"></a> 当 `条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF4Format>)，前项的 else 分支，条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF8F6F4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF8F6F4Format>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 3626 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3626)

<a id="gate-f2ef9dd051fd052f"></a> 当 `条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF4Format>)，前项的 else 分支，条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF8F6F4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF8F6F4Format>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 3628 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3628)

<a id="gate-61daab867f999a1f"></a> 当 `条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF4Format>)，前项的 else 分支，条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF8F6F4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF8F6F4Format>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@73c59c05 第 3628 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L3628)

<a id="gate-b96e53e9676db3b8"></a> 当 `条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF4Format>)，前项的 else 分支，条件分支 (cute::is_same_v<RuntimeDataTypeA, cute::UMMA::MXF8F6F4Format> && cute::is_same_v<RuntimeDataTypeB, cute::UMMA::MXF8F6F4Format>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 3115 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L3115)

## gemm_testbed_3x · `HostCollectiveDefaultEpilogue`

<a id="gate-2ed51898944698ee"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1627 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1627)

<a id="gate-915ec1545eb5c8b7"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1627 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1627)

<a id="gate-06ada7dcefeff119"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1627 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1627)

<a id="gate-322f75c22c5e05a6"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 1122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1122)

<a id="gate-383193cc9e20684a"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1629 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1629)

<a id="gate-ef8b03f44e838b8f"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1629 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1629)

<a id="gate-640a638da91f3a3a"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1629 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1629)

<a id="gate-7bba380c30c676e7"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 1124 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1124)

<a id="gate-2cf31ec87c726a26"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1624 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1624)

<a id="gate-ab2c9c2184401bcf"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 1624 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1624)

<a id="gate-ca0671ea41016ec5"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@73c59c05 第 1624 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1624)

<a id="gate-b0e46ce791599f34"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 1119 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1119)

<a id="gate-c4b9d9bdeaad5ac3"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1625 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1625)

<a id="gate-25a2f268eca81f3c"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 1625 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1625)

<a id="gate-d06e47752933e00d"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@73c59c05 第 1625 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1625)

<a id="gate-e37f11f86c58fcce"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 1120 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1120)

## gemm_testbed_3x · `HostCollectiveEpilogue`

<a id="gate-257142156db80a61"></a> `IsDefaultEpilogue<Epilogue>::value` 必须等于 `false`。 [cutlass@e8ecfad7 第 1856 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1856)

<a id="gate-02e3dff77842e781"></a> `IsDefaultEpilogue<Epilogue>::value` 必须等于 `false`。 [cutlass@f3fde583 第 1856 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1856)

<a id="gate-02d534fe4868afcd"></a> `IsDefaultEpilogue<Epilogue>::value` 必须等于 `false`。 [cutlass@73c59c05 第 1856 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1856)

<a id="gate-1412be22d044757d"></a> `IsDefaultEpilogue<Epilogue>::value` 必须等于 `false`。 [cutlass@df18f5e4 第 1351 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1351)

<a id="gate-56ede8cfe65aa7d8"></a> `cutlass::epilogue::fusion::FusionOperation`、`FusionOp` 必须满足“为后者的基类”。 [cutlass@e8ecfad7 第 1891 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1891)

<a id="gate-1eb1acad1e6e7b1c"></a> `cutlass::epilogue::fusion::FusionOperation`、`FusionOp` 必须满足“为后者的基类”。 [cutlass@f3fde583 第 1891 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1891)

<a id="gate-db665a4de02ca07d"></a> `cutlass::epilogue::fusion::FusionOperation`、`FusionOp` 必须满足“为后者的基类”。 [cutlass@73c59c05 第 1891 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1891)

<a id="gate-4d4256f14495a11a"></a> `cutlass::epilogue::fusion::FusionOperation`、`FusionOp` 必须满足“为后者的基类”。 [cutlass@df18f5e4 第 1386 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1386)

<a id="gate-3031d3b4b054ad64"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1866 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1866)

<a id="gate-110d6e6c6aa43c47"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1866 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1866)

<a id="gate-329fa30c15f6c999"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1866 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1866)

<a id="gate-282ac2f008f1bdd5"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 1361 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1361)

<a id="gate-077153602f970881"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1868 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1868)

<a id="gate-4dd462e0712cb3ff"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1868 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1868)

<a id="gate-9583f6b2b4c83be6"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1868 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1868)

<a id="gate-3d30c8eaa2382211"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 1363 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1363)

<a id="gate-4d01c4489bb1ec7c"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1863 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1863)

<a id="gate-4720fb449b2817fe"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 1863 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1863)

<a id="gate-53eeaf139941047d"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@73c59c05 第 1863 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1863)

<a id="gate-af746df611f95e39"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 1358 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1358)

<a id="gate-f20ec1453e70a6d7"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1864 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1864)

<a id="gate-e2369b75e64cfee1"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 1864 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1864)

<a id="gate-218f816adcfb034b"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@73c59c05 第 1864 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1864)

<a id="gate-af545b6789f2939c"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 1359 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1359)

## gemm_testbed_3x · `HostCollectiveMainloop`

<a id="gate-bfeaeb39717166f4"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 394 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L394)

<a id="gate-3bca4471fc5eae02"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1030 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1030)

<a id="gate-b25c1ef70c66d109"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1345 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1345)

<a id="gate-0ec73065937412b5"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@f3fde583 第 394 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L394)

<a id="gate-617dd2d2541b8e86"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1030 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1030)

<a id="gate-e89f806799297ab8"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1345 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1345)

<a id="gate-c5b33953065481e1"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@73c59c05 第 394 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L394)

<a id="gate-95b263e038711f7f"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1030 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1030)

<a id="gate-5cc8c621332e5ff8"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1345 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1345)

<a id="gate-09f41176a0b64da2"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 400 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L400)

<a id="gate-ebf937cdebb6527b"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 959 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L959)

<a id="gate-f7b740da0dc125f0"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 396 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L396)

<a id="gate-077b078eb707a1ca"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1032 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1032)

<a id="gate-2cb7aacef0b8f6e9"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1347 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1347)

<a id="gate-e10622a20c1c9165"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@f3fde583 第 396 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L396)

<a id="gate-c3adfb220f110de8"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1032 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1032)

<a id="gate-cab1891242f9aecc"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@f3fde583 第 1347 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1347)

<a id="gate-54c82db94ff26d62"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@73c59c05 第 396 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L396)

<a id="gate-7f4848ed5ddf7730"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1032 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1032)

<a id="gate-ad16d439f9baa5e1"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@73c59c05 第 1347 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L1347)

<a id="gate-40bed2d2c18aa6f6"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 402 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L402)

<a id="gate-d0d87cf89c999f4d"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 961 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L961)

## gemm_testbed_3x · `HostCollectiveMainloopSparse`

<a id="gate-fdec7d14ba8a6796"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 678 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L678)

<a id="gate-1d99026cf67858e3"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@f3fde583 第 678 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L678)

<a id="gate-e5b03c158e699a97"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@73c59c05 第 678 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L678)

<a id="gate-8504b25332051a68"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 684 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L684)

<a id="gate-ffe4c54a4d30437c"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 680 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L680)

<a id="gate-5dd942d974f0d75e"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@f3fde583 第 680 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L680)

<a id="gate-19b75015589f6603"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@73c59c05 第 680 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L680)

<a id="gate-5d2b9f9a7ef74781"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 686 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L686)

## gemm_testbed_3x · `TestbedImpl`

<a id="gate-6ac367bb7104e256"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 2697 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2697)

<a id="gate-97573a2be243e0da"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 2697 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2697)

<a id="gate-a4836535781c8721"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@73c59c05 第 2697 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x.hpp#L2697)

<a id="gate-783671637db4624a"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@df18f5e4 第 2184 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2184)

## gemm_testbed_3x_planar_complex · `Testbed3xPlanarComplex`

<a id="gate-81e548d41a9174a5"></a> `StrideA` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L112)

<a id="gate-cf7d4b7dd6bb75ff"></a> `StrideB` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L114)

<a id="gate-7b3c35d16f916de3"></a> `StrideC` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L116)

<a id="gate-eec4c5220908cec6"></a> `StrideD` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L118)

<a id="gate-8eecc2dfe1fc365a"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L97)

<a id="gate-a28551cabad0a1a7"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L98)

## gemm_testbed_3x_ptr_array · `HostCollectiveDefaultEpilogue`

<a id="gate-752cbfd68fb48068"></a> `InternalStrideC` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 885 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L885)

<a id="gate-973614d222c7e53a"></a> `InternalStrideC` 必须满足行或列主序条件。 [cutlass@f3fde583 第 885 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L885)

<a id="gate-f24cbee76bbeef0a"></a> `InternalStrideC` 必须满足行或列主序条件。 [cutlass@73c59c05 第 885 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L885)

<a id="gate-2c23ee577ff952d0"></a> `InternalStrideC` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 815 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L815)

<a id="gate-a6e5e4b38505f55a"></a> `InternalStrideD` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 887 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L887)

<a id="gate-61eaa08f455293c1"></a> `InternalStrideD` 必须满足行或列主序条件。 [cutlass@f3fde583 第 887 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L887)

<a id="gate-97bbe86acddf5e11"></a> `InternalStrideD` 必须满足行或列主序条件。 [cutlass@73c59c05 第 887 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L887)

<a id="gate-62ae22e8776280e0"></a> `InternalStrideD` 必须满足行或列主序条件。 [cutlass@df18f5e4 第 817 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L817)

<a id="gate-f2c7a0406d702a63"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 882 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L882)

<a id="gate-31be0b0fde326f37"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 882 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L882)

<a id="gate-aae9d3ba0fea0609"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@73c59c05 第 882 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L882)

<a id="gate-45aeebedbd3f1370"></a> `rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 812 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L812)

<a id="gate-fe34439631d8a81d"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 883 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L883)

<a id="gate-d1b28345b919d110"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 883 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L883)

<a id="gate-bcc21d7aca9e177e"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@73c59c05 第 883 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L883)

<a id="gate-2bb97285ab29f90d"></a> `rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 813 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L813)

## gemm_testbed_3x_ptr_array · `HostCollectiveEpilogue`

<a id="gate-bbb698c3cd91c89b"></a> `IsDefaultEpilogue<Epilogue>::value` 必须等于 `false`。 [cutlass@e8ecfad7 第 1133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1133)

<a id="gate-c2ed4e72a18afdd0"></a> `IsDefaultEpilogue<Epilogue>::value` 必须等于 `false`。 [cutlass@f3fde583 第 1133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1133)

<a id="gate-aa79e07e8ad6f8d6"></a> `IsDefaultEpilogue<Epilogue>::value` 必须等于 `false`。 [cutlass@73c59c05 第 1133 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1133)

<a id="gate-559353e6e6a3945c"></a> `IsDefaultEpilogue<Epilogue>::value` 必须等于 `false`。 [cutlass@df18f5e4 第 1063 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1063)

<a id="gate-1befd69214e726ab"></a> `cutlass::epilogue::fusion::FusionOperation`、`FusionOp` 必须满足“为后者的基类”。 [cutlass@e8ecfad7 第 1174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1174)

<a id="gate-136182875ea7445a"></a> `cutlass::epilogue::fusion::FusionOperation`、`FusionOp` 必须满足“为后者的基类”。 [cutlass@f3fde583 第 1174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1174)

<a id="gate-d535f1472e97a562"></a> `cutlass::epilogue::fusion::FusionOperation`、`FusionOp` 必须满足“为后者的基类”。 [cutlass@73c59c05 第 1174 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1174)

<a id="gate-89c33289f6732001"></a> `cutlass::epilogue::fusion::FusionOperation`、`FusionOp` 必须满足“为后者的基类”。 [cutlass@df18f5e4 第 1104 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1104)

<a id="gate-ae06934dff723024"></a> `InternalStrideC` 必须满足行或列主序条件。 [cutlass@e8ecfad7 第 1147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1147)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
