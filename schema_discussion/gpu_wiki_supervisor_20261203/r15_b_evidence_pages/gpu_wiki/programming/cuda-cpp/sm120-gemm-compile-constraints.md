# SM120 gemm · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## gemm_groupwise_sm120 · `::CutlassGroupwiseScaledGEMMSM120`

<a id="gate-d4ff35128e3b4a89"></a> 当 `编译分支 FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_` 生效时，`ScaleGranularityK` 必须等于 `128`。 [flashinfer@0cb2bc9b 第 49 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L49)

<a id="gate-ac46d7d69eea24e0"></a> 当 `编译分支 FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_` 生效时，以下任选一项：（`ScaleGranularityM` 必须等于 `1`）；（`ScaleGranularityM` 必须等于 `128`）。 [flashinfer@0cb2bc9b 第 46 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L46)

<a id="gate-f0b39743228073cc"></a> 当 `编译分支 FLASHINFER_GEMM_GEMM_GROUPWISE_SM120_CUH_` 生效时，`ScaleGranularityN` 必须等于 `128`。 [flashinfer@0cb2bc9b 第 48 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm120.cuh#L48)

## group_gemm_fp8_groupwise_sm120 · `::CutlassFP8GroupwiseScaledGroupGEMMSM120`

<a id="gate-a259d051b3cb6e9b"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM120_CUH_` 生效时，`ScaleGranularityK` 必须等于 `128`。 [flashinfer@0cb2bc9b 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L94)

<a id="gate-30da2904869bd772"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM120_CUH_` 生效时，以下任选一项：（`ScaleGranularityM` 必须等于 `1`）；（`ScaleGranularityM` 必须等于 `128`）。 [flashinfer@0cb2bc9b 第 91 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L91)

<a id="gate-47723cd6607ebbaf"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM120_CUH_` 生效时，`ScaleGranularityN` 必须等于 `128`。 [flashinfer@0cb2bc9b 第 93 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L93)

## group_gemm_mxfp4_groupwise_sm120 · `ifndef FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`

<a id="gate-77fe79d782711de4"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_` 生效时，`ScaleGranularity` 必须等于 `32`。 [flashinfer@0cb2bc9b 第 201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L201)

## group_gemm_nvfp4_groupwise_sm120 · `ifndef FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`

<a id="gate-d704d11032476842"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_` 生效时，`ScaleGranularity` 必须等于 `16`。 [flashinfer@0cb2bc9b 第 204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L204)

<a id="gate-04e29ea120754c39"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_` 生效时，`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L169)

<a id="gate-b0d2b91b81b6e423"></a> 当 `编译分支 FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_` 生效时，`ElementSFB`、`cutlass::float_ue4m3_t` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L170)

## mma_sm120 · `SM120_16x8x32_TN`

<a id="gate-f5a18708f207568c"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 47 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L47)

## mma_sm120 · `SM120_16x8x32_TN_VS`

<a id="gate-25ae2f170e527616"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1767 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1767)

## mma_sm120 · `SM120_16x8x64_TN_VS`

<a id="gate-abb4273850fb7b5a"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1775 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120.hpp#L1775)

## mma_sm120_sparse · `SM120_SPARSE_16x8x128_TN_VS`

<a id="gate-77b8a517b36d1e0c"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1968 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L1968)

## mma_sm120_sparse · `SM120_SPARSE_16x8x64_TN`

<a id="gate-784ba8deda5b8616"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 48 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L48)

## mma_sm120_sparse · `SM120_SPARSE_16x8x64_TN_VS`

<a id="gate-05df7ac1462d4740"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1962 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm120_sparse.hpp#L1962)

## mma_traits_sm120 · `::mma_unpack`

<a id="gate-d3e812ded95c8703"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 58 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L58)

<a id="gate-d1be1bf2c630f8cc"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 59 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L59)

<a id="gate-bb29f43459a8637e"></a> `TC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 60 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L60)

<a id="gate-575f800011cb58b1"></a> `TD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 57 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L57)

<a id="gate-7498eacc9d718a67"></a> `size(SFA)` 必须等于 `size<2>(Shape_MNK{})`。 [cutlass@f3fde583 第 84 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L84)

<a id="gate-dbb7d52efd028755"></a> `size(SFB)` 必须等于 `size<2>(Shape_MNK{})`。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L85)

<a id="gate-b83822ddd7741385"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L93)

<a id="gate-4a9854553679940c"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L94)

<a id="gate-6939622ac5c14533"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L99)

<a id="gate-4e0dc46e30871751"></a> `size(rD)` 必须等于 `Int<RegNumD>{}`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L98)

<a id="gate-df9af2bd0c472732"></a> `size(rSFA)` 必须等于 `Int<RegNumSFA>{}`。 [cutlass@f3fde583 第 104 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L104)

<a id="gate-f1d26774554eb59d"></a> `size(rSFB)` 必须等于 `Int<RegNumSFB>{}`。 [cutlass@f3fde583 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120.hpp#L105)

## mma_traits_sm120_sparse · `::mma_unpack`

<a id="gate-3f615a8c2d20cdec"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 68 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L68)

<a id="gate-1eb21740b86f0b24"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L141)

<a id="gate-ef538e08a7192938"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L69)

<a id="gate-bf104bfd14c4758f"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L142)

<a id="gate-024a0b672b4ae238"></a> `TC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 70 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L70)

<a id="gate-bc670b7359a62a9a"></a> `TC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L143)

<a id="gate-32e002f5f744a223"></a> `TD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L67)

<a id="gate-3ea71c9309678944"></a> `TD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L140)

<a id="gate-b81b4a048f424923"></a> `size(filter_zeros(rSFA))` 必须等于 `Int<RegNumSFA>{}`。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L109)

<a id="gate-d62e1078e895e617"></a> `size(filter_zeros(rSFB))` 必须等于 `Int<RegNumSFB>{}`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L110)

<a id="gate-bf5a7406e57e5d96"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@f3fde583 第 104 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L104)

<a id="gate-7a8a8dd5bef0ce12"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@f3fde583 第 167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L167)

<a id="gate-4270e7742cc619b7"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L106)

<a id="gate-cd35396cd80917c4"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@f3fde583 第 169 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L169)

<a id="gate-37ac8bc2e63b769a"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L108)

<a id="gate-db4faa42fb3025e4"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@f3fde583 第 171 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L171)

<a id="gate-3f15e2589bf9eee8"></a> `size(rD)` 必须等于 `Int<RegNumD>{}`。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L107)

<a id="gate-4196b76026595c9b"></a> `size(rD)` 必须等于 `Int<RegNumD>{}`。 [cutlass@f3fde583 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L170)

<a id="gate-3ea1a2fabeb84217"></a> `size(rE)` 必须等于 `Int<RegNumE>{}`。 [cutlass@f3fde583 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L105)

<a id="gate-fb2861e8bd7c80e6"></a> `size(rE)` 必须等于 `Int<RegNumE>{}`。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm120_sparse.hpp#L168)

## sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma · `::operator()`

<a id="gate-21a0d2a6c3e84ba4"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 354 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L354)

<a id="gate-9382216cc4194468"></a> `rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 353 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L353)

<a id="gate-3832bdf54557a83b"></a> `rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L353)

<a id="gate-eca83fe10984f1b2"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 355 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L355)

<a id="gate-4bd97359d2df7458"></a> `rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 354 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L354)

<a id="gate-68bf95c9429482bc"></a> `rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 354 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L354)

<a id="gate-6f4a1907a73820e1"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L356)

<a id="gate-7a3475f89c7a2882"></a> `rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 355 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L355)

<a id="gate-7779ac93238a0711"></a> `rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 355 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L355)

<a id="gate-2c26bf94d029c112"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 357 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L357)

<a id="gate-2f0b4205b8cfbd30"></a> `rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 356 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L356)

<a id="gate-86a98331e750c81c"></a> `rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 356 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L356)

<a id="gate-6dfb720e3b017099"></a> `tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@e8ecfad7 第 539 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L539)

<a id="gate-17a2d4b783e8b2bb"></a> `tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [hpc-ops@383b07ad 第 538 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L538)

<a id="gate-62e91612771a4070"></a> `tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@f3fde583 第 538 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L538)

<a id="gate-b12b3afb37ded87c"></a> `size(TiledMma{})` 必须等于 `256`。 [cutlass@e8ecfad7 第 350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L350)

<a id="gate-49ac83836aa7eb86"></a> `size(TiledMma{})` 必须等于 `256`。 [hpc-ops@383b07ad 第 349 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L349)

<a id="gate-3ceb15c60a2d85a9"></a> `size(TiledMma{})` 必须等于 `256`。 [cutlass@f3fde583 第 349 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L349)

<a id="gate-708eb5d9431090f1"></a> `size<0>(TileShape{})` 最小为 `128`。 [cutlass@e8ecfad7 第 351 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L351)

<a id="gate-1d0f36e05b6e9855"></a> `size<0>(TileShape{})` 最小为 `128`。 [hpc-ops@383b07ad 第 350 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L350)

<a id="gate-da8b780e4ce0bd9a"></a> `size<0>(TileShape{})` 最小为 `128`。 [cutlass@f3fde583 第 350 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L350)

## sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma · `GemmUniversal`

<a id="gate-0ac5f79cd6a02d08"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L106)

<a id="gate-ac74512ca44ac52f"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 106 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L106)

<a id="gate-a23d7d54b2482ed0"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L106)

<a id="gate-d98a091e6d9edbf1"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L79)

<a id="gate-890fafa22ae189c7"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 79 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L79)

<a id="gate-dff67bb77626c722"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L79)

## sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma · `TensorStorage`

<a id="gate-dd003ef17e53dab1"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm120_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L181)

<a id="gate-e2d8da854c7c8395"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm120_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 181 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L181)

<a id="gate-212d04faafc4f350"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm120_smem_capacity_bytes`。 [cutlass@f3fde583 第 181 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L181)

[返回SM120 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
