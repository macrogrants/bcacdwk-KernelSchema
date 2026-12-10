# SM90 gemm · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm90_gmma · `::mma_unpack`

<a id="gate-b4c61c92d799440e"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@f3fde583 第 422 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L422)

<a id="gate-9432414b6858c51c"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@df18f5e4 第 420 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L420)

<a id="gate-a21405503e55295b"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@f3fde583 第 423 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L423)

<a id="gate-e8966708f063d6a9"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@df18f5e4 第 421 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L421)

## mma_traits_sm90_gmma · `MakeTensor<GMMA::smem_desc<MajorMode>>::operator()`

<a id="gate-494f03379d7483fe"></a> `TEngine` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 371 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits_sm90_gmma.hpp#L371)

## mma_traits_sm90_gmma · `MakeTensor<SM90::GMMA::smem_desc<MajorMode>>::operator()`

<a id="gate-7b0e629464483b44"></a> `TEngine` 必须满足共享内存条件。 [cutlass@f3fde583 第 369 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma.hpp#L369)

<a id="gate-f1ea8514a0a87e93"></a> `TEngine` 必须满足共享内存条件。 [cutlass@df18f5e4 第 367 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm90_gmma.hpp#L367)

## mma_traits_sm90_gmma_sparse · `::mma_unpack`

<a id="gate-3c966bf470a21eed"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L161)

<a id="gate-cf2ebde451cce4e9"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L162)

<a id="gate-3e6b25a080146bbd"></a> `TC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L163)

<a id="gate-17d0b4cc7e328675"></a> `TD` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L160)

<a id="gate-676f843ba4ec2e27"></a> `DLayout`、`CLayout` 必须满足“类型相同”。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L194)

<a id="gate-3f0b4936781e122a"></a> `RegTypeD`、`void` 必须满足“类型相同”。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L192)

<a id="gate-a9d3fd769565701e"></a> `typename TD::value_type`、`typename TC::value_type` 必须满足“类型相同”。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L193)

<a id="gate-daf1d535aacc14d3"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L188)

<a id="gate-da97c83670764a4c"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@f3fde583 第 190 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L190)

<a id="gate-95430ea63a2ea219"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@f3fde583 第 198 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L198)

<a id="gate-aab8204e11280138"></a> `size(rE)` 必须等于 `Int<RegNumE>{}`。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L189)

## mma_traits_sm90_gmma_sparse · `MakeTensor<SM90::GMMA::sparse_smem_desc<MajorMode>>::operator()`

<a id="gate-6bea8a2ad48c9516"></a> `TEngine` 必须满足共享内存条件。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L116)

<a id="gate-8d52ec39b54714ef"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L117)

## sm90_gemm_allreduce_tma_warpspecialized · `::operator()`

<a id="gate-d43594ae40a84bce"></a> 当 `编译分支 !defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 304 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L304)

<a id="gate-bde84b5967f93a57"></a> 当 `编译分支 !defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L307)

<a id="gate-228b54113bea9a3d"></a> 当 `编译分支 !defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 310 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L310)

<a id="gate-b93dc00e6bb38be4"></a> 当 `编译分支 !defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 313 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L313)

<a id="gate-51ea2f70c30223fe"></a> 当 `编译分支 !defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [flashinfer@0cb2bc9b 第 334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L334)

## sm90_gemm_allreduce_tma_warpspecialized · `GemmARUniversal`

<a id="gate-100f267fe75ae030"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [flashinfer@0cb2bc9b 第 70 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L70)

<a id="gate-c488f15738e06250"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 86 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L86)

<a id="gate-28fc975dd07ec3e9"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 54 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L54)

## sm90_gemm_allreduce_tma_warpspecialized_pingpong · `::operator()`

<a id="gate-3ea6fc2fe8f42be0"></a> 当 `编译分支 !defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 312 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L312)

<a id="gate-f1491b1c001a2f7a"></a> 当 `编译分支 !defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L315)

<a id="gate-7cbebd28a0aa74fa"></a> 当 `编译分支 !defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L318)

<a id="gate-70550391f9e311d0"></a> 当 `编译分支 !defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [flashinfer@0cb2bc9b 第 321 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L321)

<a id="gate-145914d236eefde8"></a> 当 `编译分支 !defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [flashinfer@0cb2bc9b 第 456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L456)

## sm90_gemm_allreduce_tma_warpspecialized_pingpong · `GemmARUniversal`

<a id="gate-4ee2d938c574b893"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [flashinfer@0cb2bc9b 第 85 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L85)

<a id="gate-634ebdf230e15740"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [flashinfer@0cb2bc9b 第 69 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L69)

<a id="gate-43a15e1c52f8bb6d"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 52 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L52)

## sm90_gemm_array_tma_warpspecialized_cooperative · `::operator()`

<a id="gate-ed10c40a746d27a2"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@e8ecfad7 第 444 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L444)

<a id="gate-a65a257a805210be"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [hpc-ops@383b07ad 第 426 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L426)

<a id="gate-4c562587b6d7d72e"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@f3fde583 第 428 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L428)

<a id="gate-2431d66f5c7ffbe3"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@147f5673 第 429 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L429)

<a id="gate-7d728be837158171"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@71275920 第 429 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L429)

<a id="gate-0aa4ad680fbbe561"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@b46b16d0 第 444 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L444)

<a id="gate-d422963ca6b2e320"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@df18f5e4 第 386 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L386)

<a id="gate-c97f705a76bc3499"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@e8ecfad7 第 447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L447)

<a id="gate-5ee046c6f19e51c7"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [hpc-ops@383b07ad 第 429 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L429)

<a id="gate-028c38096abeb4c0"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@f3fde583 第 431 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L431)

<a id="gate-586a9a1e2773c446"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@147f5673 第 432 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L432)

<a id="gate-a4ea5da7415e748a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@71275920 第 432 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L432)

<a id="gate-7288c907a3d563c7"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@b46b16d0 第 447 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L447)

<a id="gate-e189cc1051c8fb2c"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@df18f5e4 第 389 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L389)

<a id="gate-f6ed389ddcf475f1"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L451)

<a id="gate-a6c6e3c238c36309"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 433 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L433)

<a id="gate-ea3664a8cf8a6774"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 435 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L435)

<a id="gate-5ec03a80f871948a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@147f5673 第 436 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L436)

<a id="gate-e69fca4fd9022baa"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@71275920 第 436 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L436)

<a id="gate-7a26c1b6cdb5893c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@b46b16d0 第 451 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L451)

<a id="gate-32e4b4e6df58e391"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 393 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L393)

<a id="gate-66f84e18335636f2"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 452 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L452)

<a id="gate-7c58ef21701b3eb1"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 434 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L434)

<a id="gate-8b104d3adcdfb9c9"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 436 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L436)

<a id="gate-8d1d26f9e4df873a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@147f5673 第 437 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L437)

<a id="gate-4dc6a56f70d3b775"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@71275920 第 437 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L437)

<a id="gate-656b3e9c7571b507"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@b46b16d0 第 452 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L452)

<a id="gate-82a498d441e665d9"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 394 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L394)

<a id="gate-88766086f0bf782c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L453)

<a id="gate-b53394d6777deafd"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 435 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L435)

<a id="gate-2d7245d38d6c1e00"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 437 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L437)

<a id="gate-2ebb37669e030a09"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@147f5673 第 438 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L438)

<a id="gate-ed70dba712124281"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@71275920 第 438 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L438)

<a id="gate-afe83481398db674"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@b46b16d0 第 453 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L453)

<a id="gate-e865bb74c68a6739"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 395 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L395)

<a id="gate-22268dd29b8ea5f9"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 454 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L454)

<a id="gate-af744985382f0a1a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 436 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L436)

<a id="gate-6a8f75de6ca60fa2"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 438 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L438)

<a id="gate-df3efab04c4e527c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@147f5673 第 439 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L439)

<a id="gate-179e0f35382e21c2"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@71275920 第 439 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L439)

<a id="gate-69946f4b37b67208"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@b46b16d0 第 454 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L454)

<a id="gate-9798591fa9f08e56"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 396 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L396)

<a id="gate-57c09da053882ce9"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@e8ecfad7 第 617 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L617)

<a id="gate-1b1bacf310bbd1cb"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [hpc-ops@383b07ad 第 599 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L599)

<a id="gate-0a67b50a6ad8ad9b"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@f3fde583 第 598 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L598)

<a id="gate-9e99b539aa707337"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@147f5673 第 602 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L602)

<a id="gate-99a5982cb38873f6"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@71275920 第 602 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L602)

<a id="gate-a78ca337406cb4bb"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@b46b16d0 第 617 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L617)

<a id="gate-1104d0585e88d9a9"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@df18f5e4 第 523 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L523)

<a id="gate-4c91776dd00cd72a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `256`。 [cutlass@e8ecfad7 第 441 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L441)

<a id="gate-d01c2d881ac866b4"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `256`。 [hpc-ops@383b07ad 第 423 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L423)

<a id="gate-1bb24b152a6d209a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `256`。 [cutlass@f3fde583 第 425 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L425)

<a id="gate-18a19da62531fb83"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `256`。 [cutlass@147f5673 第 426 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L426)

<a id="gate-17d2e6481b4a1dc3"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `256`。 [cutlass@71275920 第 426 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L426)

<a id="gate-ac681f8865fee04d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `256`。 [cutlass@b46b16d0 第 441 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L441)

<a id="gate-c4ebba52ab120c32"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `256`。 [cutlass@df18f5e4 第 383 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L383)

<a id="gate-87098331c4394855"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@e8ecfad7 第 442 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L442)

<a id="gate-545cdad8cfe32e16"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [hpc-ops@383b07ad 第 424 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L424)

<a id="gate-c15891c710b9b37c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@f3fde583 第 426 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L426)

<a id="gate-4287a6a93e541e7a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@147f5673 第 427 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L427)

<a id="gate-090732753705effe"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@71275920 第 427 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L427)

<a id="gate-0964e57fa03b8e4e"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@b46b16d0 第 442 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L442)

<a id="gate-7f2f74aa197ef3f3"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@df18f5e4 第 384 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L384)

## sm90_gemm_array_tma_warpspecialized_cooperative · `GemmUniversal`

<a id="gate-21feadfaa605c91e"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@df18f5e4 第 113 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L113)

<a id="gate-af361e8cec62f19c"></a> `KernelPtrArrayTmaWarpSpecializedCooperative`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L80)

<a id="gate-8856cc29f9cbb43b"></a> `TileScheduler_` 必须满足void 类型条件。 [cutlass@df18f5e4 第 114 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L114)

<a id="gate-43e21060ad350966"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 77 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L77)

## sm90_gemm_array_tma_warpspecialized_cooperative · `TileSchedulerResponseGetter`

<a id="gate-a359995c5ba4f078"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L125)

<a id="gate-f4e4d0809367f6f2"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 125 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L125)

<a id="gate-55630371f84ae9b2"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L124)

<a id="gate-04ae0df84e6fd097"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@147f5673 第 125 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L125)

<a id="gate-2428e9df9a00b64f"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 125 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L125)

<a id="gate-d2ce970e880a3a3a"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@b46b16d0 第 125 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L125)

<a id="gate-a8db8628dc01e12a"></a> `KernelPtrArrayTmaWarpSpecializedCooperative`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L92)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
