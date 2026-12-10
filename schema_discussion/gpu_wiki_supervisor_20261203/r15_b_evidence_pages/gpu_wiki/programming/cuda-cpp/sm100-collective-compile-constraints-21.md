# SM100 collective · 编译时的形状与类型条件（21）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_sparse_umma_builder · `::sm100_make_sparse_1sm_trivial_tiled_mma`

<a id="gate-db26a28360574ef2"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@71275920 第 141 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L141)

<a id="gate-897be6d9de1c2c25"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, int8_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L162)

<a id="gate-bbd89b86bf3fbfe0"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, int8_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 162 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L162)

<a id="gate-703d783f0cac4f40"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, int8_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L160)

<a id="gate-ce121904ba548182"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, int8_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 162 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L162)

## sm100_sparse_umma_builder · `::sm100_make_sparse_2sm_trivial_tiled_mma`

<a id="gate-dee4a08dac5551e3"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L180)

<a id="gate-17fa895d699debf0"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 180 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L180)

<a id="gate-00bb70143f6e5d47"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L178)

<a id="gate-89bc559cac70299e"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 180 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L180)

<a id="gate-e3c6cae844a90640"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L184)

<a id="gate-dc5ee97e901e5c07"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 184 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L184)

<a id="gate-0076d07ac59d0741"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 182 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L182)

<a id="gate-35873db332f317bc"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@71275920 第 184 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L184)

<a id="gate-dee3362186207618"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L187)

<a id="gate-a54628ff878d44a3"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 193 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L193)

<a id="gate-501b559bfdca6206"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 187 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L187)

<a id="gate-5f10d2b62c650327"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 193 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L193)

<a id="gate-9ed6e89fb2f9ab90"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 185 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L185)

<a id="gate-22d24e4e09f4624f"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L191)

<a id="gate-cc28dbf20e91121d"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@71275920 第 187 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L187)

<a id="gate-542b5b69ae71675e"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@71275920 第 193 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L193)

<a id="gate-efdbeb145df911b5"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, int8_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L214)

<a id="gate-ce756846fb5e77f0"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, int8_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 214 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L214)

<a id="gate-a1697c597188d2f5"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, int8_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L212)

<a id="gate-30e455824ef9c106"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, int8_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 214 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L214)

## sm100_sparse_umma_builder · `CollectiveBuilder`

<a id="gate-e64e7c9d15598ac8"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 313 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L313)

<a id="gate-2d2cd26270e3b214"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 313 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L313)

<a id="gate-e63ed0ed7f602132"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 308 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L308)

<a id="gate-ff07b6d8e6d4a9ec"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 313 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L313)

## sm100_umma_builder · `::get_tma_atom_A`

<a id="gate-fed34beb517e4443"></a> `ConvOp` 必须等于 `conv::Operator::kDgrad`。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L133)

<a id="gate-b20fe9a2004ae26b"></a> `ConvOp` 必须等于 `conv::Operator::kDgrad`。 [hpc-ops@383b07ad 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L129)

<a id="gate-dd9e9ee6feed6a5a"></a> `ConvOp` 必须等于 `conv::Operator::kDgrad`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L129)

<a id="gate-f5e1b6c33d6b45f3"></a> `ConvOp` 必须等于 `conv::Operator::kDgrad`。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L129)

## sm100_umma_builder · `::get_tma_atom_B`

<a id="gate-d1f46ff5c6eb2de1"></a> `ConvOp` 必须等于 `conv::Operator::kDgrad`。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L148)

<a id="gate-af7f65a11b3413dd"></a> `ConvOp` 必须等于 `conv::Operator::kDgrad`。 [hpc-ops@383b07ad 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L144)

<a id="gate-487b1f2dd19cbad5"></a> `ConvOp` 必须等于 `conv::Operator::kDgrad`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L144)

<a id="gate-d1aab740cf48aca0"></a> `ConvOp` 必须等于 `conv::Operator::kDgrad`。 [cutlass@df18f5e4 第 144 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L144)

## sm100_umma_builder · `CollectiveBuilder`

<a id="gate-44c91ac1145cc480"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@e8ecfad7 第 268 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L268)

<a id="gate-cb9ff779089ac6fc"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [hpc-ops@383b07ad 第 267 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L267)

<a id="gate-e636978de7c55caa"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@f3fde583 第 264 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L264)

<a id="gate-91411a4b9ecd6687"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@71275920 第 267 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L267)

<a id="gate-e66a1526de7dab33"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@b46b16d0 第 267 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L267)

<a id="gate-b2a1a40750b49ba3"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@df18f5e4 第 259 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L259)

<a id="gate-613bfc9b108f5024"></a> `PipelineStages` 必须大于 `0`。 [cutlass@e8ecfad7 第 300 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L300)

<a id="gate-2f975e93e9a283fa"></a> `PipelineStages` 必须大于 `0`。 [hpc-ops@383b07ad 第 301 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L301)

<a id="gate-592a6064521c9613"></a> `PipelineStages` 必须大于 `0`。 [cutlass@f3fde583 第 289 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L289)

<a id="gate-f30efd93ee1814d2"></a> `PipelineStages` 必须大于 `0`。 [cutlass@71275920 第 301 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L301)

<a id="gate-c66bad738c8d1e06"></a> `PipelineStages` 必须大于 `0`。 [cutlass@b46b16d0 第 299 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L299)

<a id="gate-a0ac38dfb08d4637"></a> `PipelineStages` 必须大于 `0`。 [cutlass@df18f5e4 第 283 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L283)

<a id="gate-d22e2b5b83c4f007"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L198)

<a id="gate-9a0411da9c641ef9"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 197 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L197)

<a id="gate-b6930128c86386ea"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L194)

<a id="gate-c823b4a324754023"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 197 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L197)

<a id="gate-724d1d91ac7e79c3"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@b46b16d0 第 197 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L197)

<a id="gate-a9277a2029987118"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 192 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L192)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
