# SM100 collective · 编译时的形状与类型条件（17）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::AccumTransformParams::accum`

<a id="gate-81d3fece95a79dfd"></a> `size<1>(EpilogueTile{})` 最大为 `size<1>(CtaShape_MNK{})`。 [hpc-ops@383b07ad 第 1096 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1096)

<a id="gate-f4003c83e206a825"></a> `size<1>(EpilogueTile{})` 最大为 `size<1>(CtaShape_MNK{})`。 [cutlass@f3fde583 第 1096 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1096)

<a id="gate-0b1ce4a24482647b"></a> `sSFA 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@e8ecfad7 第 1120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1120)

<a id="gate-82f80136d24a50b0"></a> `sSFA 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [hpc-ops@383b07ad 第 1117 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1117)

<a id="gate-8f9a630dac59c1eb"></a> `sSFA 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@f3fde583 第 1117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1117)

<a id="gate-62e1e4ff7076d837"></a> `sSFB 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@e8ecfad7 第 1132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1132)

<a id="gate-088bee42b537ac6b"></a> `sSFB 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [hpc-ops@383b07ad 第 1129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1129)

<a id="gate-36c13182c8d59645"></a> `sSFB 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@f3fde583 第 1129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1129)

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::AccumTransformParams::load_sf_init`

<a id="gate-93d8c7f2a2a0ae82"></a> `rank(decltype(gSFA_mkl){})` 必须等于 `5`。 [cutlass@e8ecfad7 第 735 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L735)

<a id="gate-b94ccbc6bd7ea8b2"></a> `rank(decltype(gSFA_mkl){})` 必须等于 `5`。 [hpc-ops@383b07ad 第 732 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L732)

<a id="gate-19408cea75dfa1a1"></a> `rank(decltype(gSFA_mkl){})` 必须等于 `5`。 [cutlass@f3fde583 第 732 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L732)

<a id="gate-7e30b9ffbef226e0"></a> `rank(decltype(gSFB_nkl){})` 必须等于 `5`。 [cutlass@e8ecfad7 第 736 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L736)

<a id="gate-e24ada3f92cab915"></a> `rank(decltype(gSFB_nkl){})` 必须等于 `5`。 [hpc-ops@383b07ad 第 733 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L733)

<a id="gate-4252bb7a663f750c"></a> `rank(decltype(gSFB_nkl){})` 必须等于 `5`。 [cutlass@f3fde583 第 733 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L733)

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::AccumTransformParams::mma`

<a id="gate-db0a361308db3954"></a> `remove_cvref_t<decltype(acc)>` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1054 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1054)

<a id="gate-33e918ce1c0c4ef1"></a> `remove_cvref_t<decltype(acc)>` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1051 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1051)

<a id="gate-ac39e5428eb57804"></a> `remove_cvref_t<decltype(acc)>` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1051 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1051)

<a id="gate-a0d0aab07f968c4f"></a> `rank(remove_cvref_t<decltype(acc)>{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1055 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1055)

<a id="gate-bc88d4b72ab77a90"></a> `rank(remove_cvref_t<decltype(acc)>{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 1052 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1052)

<a id="gate-fa7d6166cbf04501"></a> `rank(remove_cvref_t<decltype(acc)>{})` 必须等于 `3`。 [cutlass@f3fde583 第 1052 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1052)

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::AccumTransformParams::mma_init`

<a id="gate-32ca4c342b34acd1"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 787 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L787)

<a id="gate-8c89eb63120f089c"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 784 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L784)

<a id="gate-d0a0f0a7ed86d6cc"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 784 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L784)

<a id="gate-4400f75600695179"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 788 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L788)

<a id="gate-1a01a2c635957c74"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 785 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L785)

<a id="gate-fbe442fc20be5925"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 785 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L785)

<a id="gate-ea7793865f8a1dec"></a> `tCrA_ 的秩` 必须等于 `_4{}`。 [cutlass@e8ecfad7 第 768 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L768)

<a id="gate-89b11ecbc2b2e925"></a> `tCrA_ 的秩` 必须等于 `_4{}`。 [hpc-ops@383b07ad 第 765 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L765)

<a id="gate-a1c05008f2949f3c"></a> `tCrA_ 的秩` 必须等于 `_4{}`。 [cutlass@f3fde583 第 765 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L765)

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::TransformParams::load_init`

<a id="gate-e48c1490b4115de0"></a> `rank(decltype(gSFA_mkl){})` 必须等于 `5`。 [cutlass@df18f5e4 第 707 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L707)

<a id="gate-7f1d46431d890ce3"></a> `rank(decltype(gSFB_nkl){})` 必须等于 `5`。 [cutlass@df18f5e4 第 708 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L708)

<a id="gate-ded6c3d3496c9e23"></a> `rank(decltype(tSFAgSFA_mkl){})` 必须等于 `6`。 [cutlass@df18f5e4 第 731 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L731)

<a id="gate-2ce61f4d3b7814bb"></a> `rank(decltype(tSFBgSFB_nkl){})` 必须等于 `6`。 [cutlass@df18f5e4 第 732 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L732)

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::TransformParams::mma`

<a id="gate-4c7192b6bd12bf84"></a> `remove_cvref_t<decltype(acc)>` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 966 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L966)

<a id="gate-1a83375d17301ecb"></a> `rank(remove_cvref_t<decltype(acc)>{})` 必须等于 `3`。 [cutlass@df18f5e4 第 967 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L967)

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::TransformParams::mma_init`

<a id="gate-8fb5bc6d0118f2aa"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@df18f5e4 第 760 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L760)

<a id="gate-1c0da201e10da817"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@df18f5e4 第 761 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L761)

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::TransformParams::transform`

<a id="gate-7100a39a49529ef2"></a> `cosize(tTR_rSFA_layout)` 必须等于 `size(tTR_rSFA_compact)`。 [cutlass@df18f5e4 第 1089 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1089)

<a id="gate-29210e63acbfa2b9"></a> `cosize(tTR_rSFB_layout)` 必须等于 `size(tTR_rSFB_compact)`。 [cutlass@df18f5e4 第 1090 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1090)

<a id="gate-0381c1eca28e8aaf"></a> `rank(decltype(tTR_sSFA_epi){})` 必须等于 `7`。 [cutlass@df18f5e4 第 1063 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1063)

<a id="gate-b3d7a6458522792a"></a> `size<0>(EpilogueTile{})` 最大为 `size<0>(CtaShape_MNK{})`。 [cutlass@df18f5e4 第 1012 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1012)

<a id="gate-b27f6e677dc7ef80"></a> `sSFA 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@df18f5e4 第 1033 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1033)

<a id="gate-6db6baa8438aca2c"></a> `sSFB 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@df18f5e4 第 1045 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1045)

<a id="gate-7feb292d451fb5c3"></a> `size<1>(EpilogueTile{})` 最大为 `size<1>(CtaShape_MNK{})`。 [cutlass@df18f5e4 第 1013 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1013)

<a id="gate-a44167adec12c952"></a> `sSFA 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@df18f5e4 第 1034 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1034)

<a id="gate-4c643b412eaebc57"></a> `sSFB 的 mode 1 长度` 必须等于 `tAcc 的 mode 1 长度`。 [cutlass@df18f5e4 第 1046 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1046)

## sm100_mma_warpspecialized_emulated · `::transform`

<a id="gate-9d1e8a1214281294"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 591 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L591)

<a id="gate-e69a2a63f57aae8e"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 588 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L588)

<a id="gate-ea3d0c9beace493d"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@f3fde583 第 583 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L583)

<a id="gate-d8aef6d043695033"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@147f5673 第 583 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L583)

<a id="gate-9b1c733472969f43"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@df18f5e4 第 584 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L584)

<a id="gate-16fe67f0bc3b04b8"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 592 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L592)

<a id="gate-417bf17752115e6f"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 589 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L589)

<a id="gate-4d5b79298e7843a5"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 584 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L584)

<a id="gate-4591d9f3192ca094"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@147f5673 第 584 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L584)

<a id="gate-95b1ca3f13392cd0"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@df18f5e4 第 585 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L585)

## sm100_mma_warpspecialized_emulated · `CollectiveMma`

<a id="gate-8c857ec3ad82e7f2"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L230)

<a id="gate-bef6cf1cbb880117"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 227 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L227)

<a id="gate-9de08876aa6ae6bb"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 222 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L222)

<a id="gate-dc4cd48edd1c06f3"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@147f5673 第 222 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L222)

<a id="gate-7f9dca1762601acc"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L223)

<a id="gate-3a38574b3b55e3a5"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L234)

<a id="gate-4f43bceffc5c3a0c"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 231 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L231)

<a id="gate-518d3ee5f2f2dc01"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 226 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L226)

<a id="gate-b6ae1d04ef164f60"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@147f5673 第 226 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L226)

<a id="gate-5be0f014baff5e7b"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 227 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L227)

<a id="gate-4f94896bf1575dc0"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L231)

<a id="gate-a0891206aa7470f4"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 228 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L228)

<a id="gate-64b18eaf532eb492"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L223)

<a id="gate-cfa8901cb86ac014"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@147f5673 第 223 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L223)

<a id="gate-1459cf268d842f52"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 224 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L224)

<a id="gate-6c206c8dbad16bd8"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 235 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L235)

<a id="gate-ae76c01cc3c2a85f"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 232 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L232)

<a id="gate-f9d568c9eab2fcc8"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 227 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L227)

<a id="gate-93e663b792558600"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@147f5673 第 227 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L227)

<a id="gate-6167a5ca91da43b5"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 228 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L228)

<a id="gate-12d5468b02feb5d4"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L216)

<a id="gate-c11d0c5539ca517f"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [hpc-ops@383b07ad 第 213 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L213)

<a id="gate-be980cd3dc3fce20"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L208)

<a id="gate-66bdac436173c0de"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [cutlass@147f5673 第 208 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L208)

<a id="gate-1c3873cd86ecb56c"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [cutlass@df18f5e4 第 209 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L209)

<a id="gate-725f1d8a37bb1766"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L259)

<a id="gate-3441e680773f06d5"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 256 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L256)

<a id="gate-7089a0fb55312f74"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 251 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L251)

<a id="gate-ca292d47460cf876"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 251 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L251)

<a id="gate-e16721dc7c26a0fb"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 252 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L252)

<a id="gate-25d1f64f79736197"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 263 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L263)

<a id="gate-c8f2072f5aa221d8"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 260 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L260)

<a id="gate-079bae52ebb607ad"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L255)

<a id="gate-6e7cc4d72ff0f19b"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@147f5673 第 255 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L255)

<a id="gate-39a5ea58e1246944"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 256 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L256)

<a id="gate-81b5de6161f77d92"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 265 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L265)

<a id="gate-b60e5be3cb86b3fb"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 262 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L262)

<a id="gate-8b116e80be1aa9d0"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 257 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L257)

<a id="gate-47f541b1d361ebf3"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@147f5673 第 257 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L257)

<a id="gate-51f3aa4323ab7559"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 258 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L258)

<a id="gate-cb3fc3f1ff02c7d6"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@e8ecfad7 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L257)

<a id="gate-6edf93989ac5aa5d"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [hpc-ops@383b07ad 第 254 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L254)

<a id="gate-7004611ce6540d8f"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@f3fde583 第 249 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L249)

<a id="gate-cfd3d2ff1ecde559"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@147f5673 第 249 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L249)

<a id="gate-eca33ffc03e5a469"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@df18f5e4 第 250 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L250)

<a id="gate-204e57b532d601ee"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [cutlass@e8ecfad7 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L211)

<a id="gate-fa2bc07fac0f6bd7"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [hpc-ops@383b07ad 第 208 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L208)

<a id="gate-7388fdc955a60b62"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [cutlass@f3fde583 第 203 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L203)

<a id="gate-a49be97f2ef97395"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [cutlass@147f5673 第 203 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L203)

<a id="gate-acbf02b78d92b2df"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [cutlass@df18f5e4 第 204 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L204)

<a id="gate-36154189564c7c86"></a> `ElementA`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L174)

<a id="gate-c07f9807ce1ec2e1"></a> `ElementA`、`float` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 171 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L171)

<a id="gate-67ccb445679ccde4"></a> `ElementA`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 171 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L171)

<a id="gate-f8b4cae10b3d1a7d"></a> `ElementA`、`float` 必须满足“类型相同”。 [cutlass@147f5673 第 171 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L171)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
