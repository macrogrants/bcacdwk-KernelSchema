# SM100 collective · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-879031d6098f61e"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L177)

<a id="pred-6d4ee0d51b9ca93"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 147 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L147)

<a id="pred-1443d87d655d700"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 177 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L177)

<a id="pred-91b69560dc7e835"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 177 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L177)

<a id="pred-734fe098069b95f"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L141)

<a id="pred-af8b87c048746e1"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 177 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L177)

<a id="pred-b313c21ff835d7d"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L148)

<a id="pred-dc7d5b013028eda"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L144)

<a id="pred-d0a65a994e4ad19"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 147 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L147)

<a id="pred-01dabf128d4bcda"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L135)

<a id="pred-6354e621f100e1a"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 140 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L140)

<a id="pred-285aaed1856d7bd"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 147 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L147)

<a id="pred-c3cf4a03f5fe662"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 147 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L147)

<a id="pred-c6461da8e0cea2d"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 147 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L147)

<a id="pred-aaefd682b2f98a2"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L172)

<a id="pred-77fd229d25bf299"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L135)

<a id="pred-c23401347d0c46d"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `BuilderScheduleTag, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 135 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L135)

<a id="pred-aa68c2705dd68e8"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 276 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L276)

<a id="pred-da4b0d2fae94647"></a> `sm100_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 198 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L198)

<a id="pred-4ebfadc67e50f50"></a> `sm100_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L199)

<a id="pred-acedac701c2c5d1"></a> `sm100_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 198 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L198)

<a id="pred-dc20cda54a91818"></a> `sm100_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 198 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L198)

<a id="pred-8030cade721acec"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 281 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L281)

<a id="pred-e625d382e4ae496"></a> `sm100_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 193 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L193)

<a id="pred-23837ac643a7985"></a> `sm100_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 198 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L198)

<a id="pred-8e862ea40e25fcc"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 157 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L157)

<a id="pred-ecd6980483c7d78"></a> `sm100_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L195)

<a id="pred-cdb2fec90a4edd4"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 279 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L279)

<a id="pred-2ef522ddec3f197"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 279 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L279)

<a id="pred-b3e1c74ea7a6041"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 281 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L281)

<a id="pred-d8de16c624489e1"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `ElementA, ElementB` 成立。 [原特化第 281 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L281)

<a id="pred-fcc639ce4eb0b73"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `check_input_datatypes` 必须对 `KernelScheduleType, ElementPairA, ElementPairB, UmmaMajorA, UmmaMajorB` 成立。 [原特化第 628 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L628)

<a id="pred-bdd8d06f04c392e"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `sm100_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, UmmaMajorA, UmmaMajorB, KernelScheduleType, is_2sm` 成立。 [原特化第 645 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L645)

<a id="pred-aed5cc98ea873f3"></a> `sm100_umma_builder`。编译期类型判定 `sm100_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, UmmaMajorA, UmmaMajorB, KernelScheduleType, is_2sm` 成立。 [原特化第 208 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L208)

<a id="pred-a451d1e949db3b1"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `sm100_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, UmmaMajorA, UmmaMajorB, KernelScheduleType, is_2sm` 成立。 [原特化第 182 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L182)

<a id="pred-e772f9c096411d3"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 303 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L303)

<a id="pred-1075f9a3452e216"></a> `sm100_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L213)

<a id="pred-a977cd7cb46b78c"></a> `sm100_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L214)

<a id="pred-0dfde11820c52b7"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 164 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L164)

<a id="pred-afa337eb20fd9fa"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L158)

<a id="pred-d6028d5641f07a6"></a> `sm100_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 213 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L213)

<a id="pred-4befba5a099c18c"></a> `sm100_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 213 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L213)

<a id="pred-675c0204663a38a"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L165)

<a id="pred-f724c7be85bc0e9"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L161)

<a id="pred-3ece1aff518c14a"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 164 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L164)

<a id="pred-a23815cbeec6df5"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L152)

<a id="pred-3173a1fe6d23571"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 157 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L157)

<a id="pred-52ac69584a87838"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 308 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L308)

<a id="pred-672351bed162763"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 164 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L164)

<a id="pred-7f7d02a4dd376ba"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 164 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L164)

<a id="pred-a8ffa989ac1a7ee"></a> `sm100_blockscaled_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 164 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L164)

<a id="pred-b866d603777c917"></a> `sm100_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 213 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L213)

<a id="pred-b2c4b1e9a39d015"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 152 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L152)

<a id="pred-8724bae1464ad1c"></a> `sm100_blockscaled_mixed_tma_cpasync_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 152 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L152)

<a id="pred-f9c123f07f20296"></a> `sm100_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L210)

<a id="pred-67403d256c820a6"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 306 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L306)

<a id="pred-daa745295a28341"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 306 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L306)

<a id="pred-9b8a0b592477377"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 308 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L308)

<a id="pred-0e8ad70815c5f46"></a> `sm100_blockwise_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMma, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, false , is_2sm` 成立。 [原特化第 308 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L308)

<a id="pred-bba6041cd1ab37a"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L193)

<a id="pred-185ce4fe9753be8"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 193 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L193)

<a id="pred-78fbd69a2601fcc"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 193 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L193)

<a id="pred-1560ee8737d8c23"></a> `sm100_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 328 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L328)

<a id="pred-cc320f910e23f00"></a> `sm100_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 328 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L328)

<a id="pred-f2298ced5339ba4"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 193 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L193)

<a id="pred-676e42b5bd3bd7d"></a> `sm100_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 328 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L328)

<a id="pred-d7ad000c25c79dc"></a> `sm100_blockscaled_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L188)

<a id="pred-13defbd596c3c96"></a> `sm100_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 328 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L328)

<a id="pred-c15764d905859f5"></a> `sm100_sparse_umma_builder`。编译期类型判定 `sm1xx_gemm_check_for_f8f6f4_mix8bit_requirement` 必须对 `ElementAMmaRaw, ElementBMma, TileShape_MNK, ClusterShape_MNK, GmemLayoutATag, GmemLayoutBTag, true , is_2sm` 成立。 [原特化第 323 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L323)

<a id="pred-a30d8219386dabe"></a> `sm100_blockscaled_sparse_umma_builder`。（`UseMxf8f6f4` 必须为真）或（（编译期类型判定 `is_k_major_A` 必须对 `GmemLayoutATag` 成立）且（编译期类型判定 `is_k_major_B` 必须对 `GmemLayoutBTag` 成立））。 [原特化第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L187)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-b41b573db)
