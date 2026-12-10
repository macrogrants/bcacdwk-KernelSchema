# SM120 collective · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-ae3ccedac5f7129"></a> `sm120_blockscaled_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L103)

<a id="pred-00b5dce52a398a6"></a> `sm120_blockscaled_sparse_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 178 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L178)

<a id="pred-aab97e1b2d1bb47"></a> `sm120_blockscaled_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L99)

<a id="pred-e71178b251af956"></a> `sm120_blockscaled_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 99 行](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L99)

<a id="pred-8d30a9fa522c773"></a> `sm120_blockscaled_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 99 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L99)

<a id="pred-989b4bdd86f5a23"></a> `sm120_blockscaled_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 99 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L99)

<a id="pred-760ba38ded341f4"></a> `sm120_blockscaled_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 99 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L99)

<a id="pred-570501390af02a4"></a> `sm120_blockscaled_sparse_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 178 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L178)

<a id="pred-432853f01eed219"></a> `sm120_blockscaled_sparse_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L178)

<a id="pred-5be3b5943fe9695"></a> `sm120_blockscaled_sparse_mma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L178)

<a id="pred-16dbcd6ad8753b6"></a> `sm120_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立。 [原特化第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L101)

<a id="pred-12dd72740444990"></a> `sm120_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立。 [原特化第 103 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L103)

<a id="pred-33e9ca9233df840"></a> `sm120_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立。 [原特化第 103 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L103)

<a id="pred-8036d162727e14d"></a> `sm120_blockwise_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立。 [原特化第 164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L164)

<a id="pred-49ef6704e931ed1"></a> `sm120_blockwise_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立。 [原特化第 164 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L164)

<a id="pred-16c2127db675a21"></a> `sm120_blockwise_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立。 [原特化第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L164)

<a id="pred-605ca958c39cc5a"></a> `sm120_array_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立。 [原特化第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L105)

<a id="pred-8bdcc2dfdba60ea"></a> `sm120_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立。 [原特化第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L103)

<a id="pred-0772e47db6b3771"></a> `sm120_sparse_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true` 成立。 [原特化第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L179)

<a id="pred-131299195be165c"></a> `sm120_sparse_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true` 成立。 [原特化第 179 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L179)

<a id="pred-28dec4b04178b04"></a> `sm120_sparse_mma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true` 成立。 [原特化第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L179)

<a id="pred-89382d6ca0d2ab5"></a> `sm120_blockscaled_mma_builder`。（排除以下情形（`KernelScheduleMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立）。 [原特化第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L125)

<a id="pred-22706676517b6df"></a> `sm120_blockscaled_mma_builder`。（排除以下情形（`KernelScheduleMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立）。 [原特化第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L121)

<a id="pred-c3a92266f0e7953"></a> `sm120_blockscaled_mma_builder`。（排除以下情形（`KernelScheduleMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立）。 [原特化第 121 行](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L121)

<a id="pred-6082075586b6bfb"></a> `sm120_blockscaled_mma_builder`。（排除以下情形（`KernelScheduleMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立）。 [原特化第 121 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L121)

<a id="pred-e3f7233d4e27978"></a> `sm120_blockscaled_mma_builder`。（排除以下情形（`KernelScheduleMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立）。 [原特化第 121 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L121)

<a id="pred-a12b65a2f4962b6"></a> `sm120_blockscaled_mma_builder`。（排除以下情形（`KernelScheduleMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false` 成立）。 [原特化第 121 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L121)

<a id="pred-43ca3336a16dfa0"></a> `sm120_blockscaled_sparse_mma_builder`。（排除以下情形（`KernelScheduleSparseMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true` 成立）。 [原特化第 202 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L202)

<a id="pred-e5290116b170d59"></a> `sm120_blockscaled_sparse_mma_builder`。（排除以下情形（`KernelScheduleSparseMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true` 成立）。 [原特化第 202 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L202)

<a id="pred-1602e08f0d74b66"></a> `sm120_blockscaled_sparse_mma_builder`。（排除以下情形（`KernelScheduleSparseMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true` 成立）。 [原特化第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L202)

<a id="pred-0ff2545270f7644"></a> `sm120_blockscaled_sparse_mma_builder`。（排除以下情形（`KernelScheduleSparseMxf8f6f4Sm120`、`BuilderScheduleTag` 必须满足“为后者的基类”））或（编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true` 成立）。 [原特化第 202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L202)

<a id="pred-1fed65a70d70bbb"></a> `sm120_blockscaled_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L223)

<a id="pred-8f34bcdeae2b24b"></a> `sm120_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L153)

<a id="pred-5f9d2193fc78fcc"></a> `sm120_mma_array_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 192 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L192)

<a id="pred-5a84d718af3eb80"></a> `sm120_mma_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L186)

<a id="pred-663ab2528eaf6f3"></a> `sm120_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 183 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L183)

<a id="pred-167377c0e574fb2"></a> `sm120_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L183)

<a id="pred-a6da6ce1ed42393"></a> `sm120_blockscaled_mma_array_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 215 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L215)

<a id="pred-bfa0479a4d7f98b"></a> `sm120_mma_array_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L158)

<a id="pred-d23d846ca6a502a"></a> `sm120_mma_array_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L192)

<a id="pred-89eb39f00da6ab6"></a> `sm120_blockscaled_mma_array_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 215 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L215)

<a id="pred-cfb3c1118244d09"></a> `sm120_blockscaled_mma_array_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 215 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L215)

<a id="pred-2d877f0dd05f361"></a> `sm120_blockscaled_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 224 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L224)

<a id="pred-6c99e054f8e4858"></a> `sm120_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 183 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L183)

<a id="pred-418b369bc6701b9"></a> `sm120_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L153)

<a id="pred-a2ccccbde878ed4"></a> `sm120_blockscaled_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L221)

<a id="pred-1d5e0a0307a3f86"></a> `sm120_blockscaled_mma_array_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L215)

<a id="pred-62468c096876e80"></a> `sm120_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L183)

<a id="pred-11a6fdac3306401"></a> `sm120_mma_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L186)

<a id="pred-c5ec827efdc1618"></a> `sm120_blockscaled_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L210)

<a id="pred-bd058d25db240b4"></a> `sm120_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 153 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L153)

<a id="pred-536c82703d5a234"></a> `sm120_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 153 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L153)

<a id="pred-7390379b22827c5"></a> `sm120_blockscaled_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 210 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L210)

<a id="pred-75e70a3e5428a5e"></a> `sm120_blockscaled_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 210 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L210)

<a id="pred-e2c34283b883044"></a> `sm120_mma_array_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 192 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L192)

<a id="pred-7e1e951ac27e589"></a> `sm120_mma_array_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 192 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L192)

<a id="pred-94a0125e0b4d8e0"></a> `sm120_mma_array_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L192)

<a id="pred-92d10b842d1c59c"></a> `sm120_mma_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 186 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L186)

<a id="pred-4692bd11d68aaf9"></a> `sm120_blockscaled_mma_array_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L226)

<a id="pred-ab88c70daddf89a"></a> `sm120_mma_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 186 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L186)

<a id="pred-b499a5a2867453b"></a> `sm120_mma_tma_blockwise_scaling`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 186 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L186)

<a id="pred-9b396386d89ec8e"></a> `sm120_blockscaled_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 224 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L224)

<a id="pred-617bdf940132c3c"></a> `sm120_blockscaled_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 210 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L210)

<a id="pred-aa98c3f3a9a47f9"></a> `sm120_blockscaled_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 224 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L224)

<a id="pred-dc3c6031fe65135"></a> `sm120_blockscaled_sparse_mma_tma`。（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））且（排除以下情形（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”））。 [原特化第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L224)

<a id="pred-ceaec9a2a73faf3"></a> `sm120_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L80)

<a id="pred-9a798a8f7101ffa"></a> `sm120_sparse_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L159)

<a id="pred-3aa57a439c47bef"></a> `sm120_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 82 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L82)

<a id="pred-b1268564d11fdc5"></a> `sm120_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 82 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L82)

<a id="pred-10c3066b474ca0e"></a> `sm120_blockwise_mma_builder`。（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementA` 成立）且（编译期类型判定 `is_sm10x_f8f6f4_element` 必须对 `ElementB` 成立）。 [原特化第 132 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L132)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-51fd5f3fe)
