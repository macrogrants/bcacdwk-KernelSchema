# SM100 collective · 编译时的形状与类型条件（7）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_common · `::sm100_make_1sm_ts_trivial_tiled_mma`

<a id="gate-80cc12134d2d07c0"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@b46b16d0 第 502 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L502)

<a id="gate-6d4d4f6a51ab7fd0"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 501 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L501)

<a id="gate-c180dfad35f23600"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 507 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L507)

<a id="gate-39e8d0f55ef9d22c"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 505 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L505)

<a id="gate-3870a9fef9c2dcc7"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 511 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L511)

<a id="gate-edda8575b5f17c02"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@b46b16d0 第 505 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L505)

<a id="gate-e5f081a51c5859aa"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@b46b16d0 第 511 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L511)

<a id="gate-f32f38762771f0f8"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 517 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L517)

<a id="gate-af488f428fe60d8f"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 521 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L521)

<a id="gate-30d452d3d7256f11"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 521 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L521)

## sm100_common · `::sm100_make_2sm_trivial_tiled_mma`

<a id="gate-230dcfc3859a3b3f"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 375 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L375)

<a id="gate-f56254d6cceafd70"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 377 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L377)

<a id="gate-85bc0f6452ea3be1"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 377 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L377)

<a id="gate-eef963b4551e73b4"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 377 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L377)

<a id="gate-c0332fad6fd3f506"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@b46b16d0 第 377 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L377)

<a id="gate-a5701f3f6708a4ee"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@df18f5e4 第 374 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L374)

<a id="gate-4d76bb43caaf004d"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 379 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L379)

<a id="gate-4f8cbfff9110759b"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 381 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L381)

<a id="gate-d01a8935a4f9b09a"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 381 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L381)

<a id="gate-ba2ec087340f98fe"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 381 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L381)

<a id="gate-3fffd787b7ac67a4"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@b46b16d0 第 381 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L381)

<a id="gate-abde97521ca1bb10"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@df18f5e4 第 378 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L378)

<a id="gate-1ed230447ddc87ae"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 382 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L382)

<a id="gate-923d606128e3154d"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L388)

<a id="gate-2cefe0c9595c7a26"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 384 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L384)

<a id="gate-a1cdbea72de399a9"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 390 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L390)

<a id="gate-914eab0d54b040d9"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 384 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L384)

<a id="gate-7d74eb1807c22bc5"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 390 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L390)

<a id="gate-54d64f2bfe72a62f"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@147f5673 第 384 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L384)

<a id="gate-323e709262f5ae5d"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@147f5673 第 390 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L390)

<a id="gate-f3a0803f014f5148"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@b46b16d0 第 384 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L384)

<a id="gate-f2e532a1063f08da"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@b46b16d0 第 390 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L390)

<a id="gate-2ece4ec0e13d6200"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@df18f5e4 第 381 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L381)

<a id="gate-8cd3e301cc6cd97a"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@df18f5e4 第 387 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L387)

<a id="gate-b9e745e6e07389ab"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 422 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L422)

<a id="gate-34d82d5158d9e59b"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 426 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L426)

<a id="gate-3655929a46f9408a"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 426 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L426)

<a id="gate-21a40fae7ba8cde8"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 426 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L426)

<a id="gate-7649599424667e92"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 426 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L426)

<a id="gate-081bf898d03cf5f6"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 423 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L423)

## sm100_common · `::sm100_make_2sm_ts_trivial_tiled_mma`

<a id="gate-7d90d2a55585c2f1"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 537 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L537)

<a id="gate-2fece15ea9382cc4"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 541 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L541)

<a id="gate-ea46c78ba4bbc981"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@b46b16d0 第 541 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L541)

<a id="gate-fe2412ad167b730a"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 541 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L541)

<a id="gate-f4b91a1afc7eb4ff"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 545 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L545)

<a id="gate-64de205350e25989"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@b46b16d0 第 545 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L545)

<a id="gate-3ae4c44c2dad0bbc"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 544 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L544)

<a id="gate-caf2f1281d54d31b"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 550 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L550)

<a id="gate-2553dce32f765702"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 548 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L548)

<a id="gate-fdd3f4d00b9a1554"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 554 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L554)

<a id="gate-a754e59a4e1a4452"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@b46b16d0 第 548 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L548)

<a id="gate-30ff0241e8a891c8"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)` 生效时，`ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@b46b16d0 第 554 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L554)

<a id="gate-1d974a68ede43e84"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 560 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L560)

<a id="gate-e1ef044716f3de02"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 564 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L564)

<a id="gate-38b65c3166224b3a"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::bfloat16_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMma, int8_t> &#124;&#124; cute::is_same_v<ElementAMma, uint8_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 564 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L564)

## sm100_common · `::sm100_make_blockscaled_1sm_trivial_tiled_mma`

<a id="gate-ea8beef25e64e7b4"></a> `M` 必须等于 `128`。 [cutlass@e8ecfad7 第 828 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L828)

<a id="gate-bf229db0134ca46c"></a> `M` 必须等于 `128`。 [hpc-ops@383b07ad 第 833 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L833)

<a id="gate-f5b76c941464d325"></a> `M` 必须等于 `128`。 [cutlass@f3fde583 第 697 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L697)

<a id="gate-790d804fb82b0ffa"></a> `M` 必须等于 `128`。 [cutlass@147f5673 第 697 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L697)

<a id="gate-8b43ca889fe2f39a"></a> `M` 必须等于 `128`。 [cutlass@b46b16d0 第 833 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L833)

<a id="gate-061a2a81d38564d8"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@e8ecfad7 第 832 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L832)

<a id="gate-f123dfc5b3fbc9e8"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [hpc-ops@383b07ad 第 837 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L837)

<a id="gate-352fff5bef27c76d"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@f3fde583 第 701 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L701)

<a id="gate-ef585ce799f47ad2"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@147f5673 第 701 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L701)

<a id="gate-09346a92579a8829"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@b46b16d0 第 837 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L837)

<a id="gate-c58e399a4f63b276"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 868 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L868)

<a id="gate-84657e3d2fe086dd"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 873 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L873)

<a id="gate-05535395d0bf2810"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 737 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L737)

<a id="gate-ea1d557bcfc37532"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 737 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L737)

<a id="gate-790b9673912b90e4"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 873 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L873)

## sm100_common · `::sm100_make_blockscaled_2sm_trivial_tiled_mma`

<a id="gate-51bbd90abbc975a0"></a> `M` 必须等于 `256`。 [cutlass@e8ecfad7 第 888 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L888)

<a id="gate-eddfa33b91629f28"></a> `M` 必须等于 `256`。 [hpc-ops@383b07ad 第 893 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L893)

<a id="gate-5fa02fdf43afc4cc"></a> `M` 必须等于 `256`。 [cutlass@f3fde583 第 757 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L757)

<a id="gate-c3b78f0a6e00b374"></a> `M` 必须等于 `256`。 [cutlass@147f5673 第 757 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L757)

<a id="gate-86202e86a8f2c3bc"></a> `M` 必须等于 `256`。 [cutlass@b46b16d0 第 893 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L893)

<a id="gate-6b002bc12d176ab2"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@e8ecfad7 第 892 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L892)

<a id="gate-02e246237011cae2"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [hpc-ops@383b07ad 第 897 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L897)

<a id="gate-b71c040f81ff8284"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@f3fde583 第 761 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L761)

<a id="gate-acc4d47fabf8967a"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@147f5673 第 761 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L761)

<a id="gate-3ded6bcd001fd49a"></a> 以下任选一项：（`N` 必须等于 `64`）；（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@b46b16d0 第 897 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L897)

<a id="gate-21082d575a6c9ecf"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 927 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L927)

<a id="gate-48feb50abd570d34"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 932 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L932)

<a id="gate-338f39c1baa7dd54"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 796 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L796)

<a id="gate-7fbcd4005345e2fb"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 796 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L796)

<a id="gate-84b291be7622cc12"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 932 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L932)

## sm100_common · `::sm100_make_tiled_mma`

<a id="gate-90549321be837bad"></a> 当 `条件分支 (cute::is_same_v<KernelScheduleType, KernelImplicitTmaWarpSpecialized2SmSm100>)，前项的 else 分支，条件分支 (cute::is_same_v<KernelScheduleType, KernelImplicitTmaWarpSpecialized1SmSm100>)，前项的 else 分支，条件分支 (cute::is_same_v<KernelScheduleType, KernelScheduleAuto>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L184)

<a id="gate-9269c3e38c1b4263"></a> 当 `条件分支 (cute::is_same_v<KernelScheduleType, KernelImplicitTmaWarpSpecialized2SmSm100>)，前项的 else 分支，条件分支 (cute::is_same_v<KernelScheduleType, KernelImplicitTmaWarpSpecialized1SmSm100>)，前项的 else 分支，条件分支 (cute::is_same_v<KernelScheduleType, KernelScheduleAuto>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 184 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_common.inl#L184)

<a id="gate-05dead97863e8615"></a> 当 `条件分支 (cute::is_same_v<KernelScheduleType, KernelImplicitTmaWarpSpecialized2SmSm100>)，前项的 else 分支，条件分支 (cute::is_same_v<KernelScheduleType, KernelImplicitTmaWarpSpecialized1SmSm100>)，前项的 else 分支，条件分支 (cute::is_same_v<KernelScheduleType, KernelScheduleAuto>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_common.inl#L184)

## sm100_common · `::sm100_make_trivial_fastFP32_tiled_mma`

<a id="gate-1fb7a05cf6fc852b"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 653 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L653)

<a id="gate-f0dcd9bf065903a8"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 657 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L657)

<a id="gate-790846c36d2c6f64"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 567 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L567)

<a id="gate-9e67bf670e947448"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 567 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L567)

<a id="gate-82610705d2b23374"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 657 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L657)

<a id="gate-8eb34fd868569c9b"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, KernelScheduleType> )，前项的 else 分支，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 564 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L564)

## sm100_common · `::sm100_make_trivial_interleaved_complex_tf32_tiled_mma`

<a id="gate-2f671978f6880ebb"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )` 生效时，以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 668 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L668)

<a id="gate-f5e1bd770a91f5d4"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )` 生效时，以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 672 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L672)

<a id="gate-873d0a8871df8542"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )` 生效时，以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@b46b16d0 第 672 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L672)

<a id="gate-95cf5a2fa7e949b5"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )` 生效时，以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 678 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L678)

<a id="gate-9ded3a41e5fbe458"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )` 生效时，以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 682 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L682)

<a id="gate-a4d6f34f3d448e18"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )` 生效时，以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@b46b16d0 第 682 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L682)

<a id="gate-9dc9fd4ec678727e"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )` 生效时，同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 672 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L672)

<a id="gate-3f52105aa61223ad"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )` 生效时，同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L681)

<a id="gate-f67848ced9240fe9"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )` 生效时，同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 676 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L676)

<a id="gate-7b24312d371a1f02"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )` 生效时，同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 685 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L685)

<a id="gate-46335ba1a4f29405"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )` 生效时，同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@b46b16d0 第 676 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L676)

<a id="gate-66173a39353b8022"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag> )` 生效时，同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@b46b16d0 第 685 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L685)

## sm100_common · `::sm100_make_trivial_mixed_input_tiled_mma`

<a id="gate-9a09bd042a09029b"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule1Sm, KernelScheduleType> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 765 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L765)

<a id="gate-a3f71ff4b7befb51"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule1Sm, KernelScheduleType> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 770 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L770)

<a id="gate-4c33cdd75e61c2fa"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule1Sm, KernelScheduleType> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 634 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L634)

<a id="gate-c6e5938a84d3eaab"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule1Sm, KernelScheduleType> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 634 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L634)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
