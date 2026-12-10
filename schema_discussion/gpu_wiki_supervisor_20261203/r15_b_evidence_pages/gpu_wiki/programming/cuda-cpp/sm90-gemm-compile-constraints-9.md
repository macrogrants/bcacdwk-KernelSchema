# SM90 gemm · 编译时的形状与类型条件（9）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_gemm_array_tma_warpspecialized_cooperative · `TileSchedulerResponseGetter`

<a id="gate-bdd5c8c358e18e30"></a> `KernelPtrArrayTmaWarpSpecializedCooperative`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [hpc-ops@383b07ad 第 92 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L92)

<a id="gate-c6d7084f3110acc6"></a> `KernelPtrArrayTmaWarpSpecializedCooperative`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L91)

<a id="gate-1ced90dd2960cff0"></a> `KernelPtrArrayTmaWarpSpecializedCooperative`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@147f5673 第 92 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L92)

<a id="gate-5c351ceedf13b88e"></a> `KernelPtrArrayTmaWarpSpecializedCooperative`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@71275920 第 92 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L92)

<a id="gate-7dbd20b349c662bd"></a> `KernelPtrArrayTmaWarpSpecializedCooperative`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@b46b16d0 第 92 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L92)

<a id="gate-36cc138737881e73"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（同时满足：（`IsGroupedGemmKernel` 必须为真）；（`GroupScheduler`、`TileScheduler_` 必须满足“为后者的基类”））。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L130)

<a id="gate-504e317c95fd15ec"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L89)

<a id="gate-58afba3042f96e91"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 89 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L89)

<a id="gate-3e0318a504d06631"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L88)

<a id="gate-2bb8c4d2857f111e"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@147f5673 第 89 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L89)

<a id="gate-5f346535585ec876"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L89)

<a id="gate-8b5db86454514bed"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@b46b16d0 第 89 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L89)

## sm90_gemm_array_tma_warpspecialized_pingpong · `::operator()`

<a id="gate-36c4cceb68452c49"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@e8ecfad7 第 454 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L454)

<a id="gate-4b820a6b6a8e659f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [hpc-ops@383b07ad 第 436 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L436)

<a id="gate-fabb70a88f36b34a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@f3fde583 第 438 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L438)

<a id="gate-eaf6af3610d5a45a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@147f5673 第 439 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L439)

<a id="gate-e4f0e44669c3b188"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@71275920 第 439 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L439)

<a id="gate-bc715efa36217d82"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@b46b16d0 第 454 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L454)

<a id="gate-8a3ecc002429e49d"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`NumMmaWarpGroups` 必须等于 `2`。 [cutlass@df18f5e4 第 395 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L395)

<a id="gate-10c8a628a3070363"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@e8ecfad7 第 457 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L457)

<a id="gate-9beb837ceb9920b6"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [hpc-ops@383b07ad 第 439 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L439)

<a id="gate-08aa5c9a2dac1071"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@f3fde583 第 441 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L441)

<a id="gate-9d41119e28bff1e0"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@147f5673 第 442 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L442)

<a id="gate-7a113013755c272e"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@71275920 第 442 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L442)

<a id="gate-1221e3eaa50afe78"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@b46b16d0 第 457 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L457)

<a id="gate-76776e7b0bef59a5"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支，条件分支 (cutlass::epilogue::collective::detail::sm90_is_ptr_array_tma_dispatch_policy_v<typename CollectiveEpilogue::DispatchPolicy>)` 生效时，`NumMmaWarpGroups` 必须等于 `CollectiveEpilogue::NumEpilogueWarpGroups`。 [cutlass@df18f5e4 第 398 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L398)

<a id="gate-bf4489f42b115a13"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 461 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L461)

<a id="gate-28b82a243dd7781d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 443 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L443)

<a id="gate-4d82fac0b919a389"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 445 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L445)

<a id="gate-553b4414865c045c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@147f5673 第 446 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L446)

<a id="gate-811b92858359aa76"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@71275920 第 446 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L446)

<a id="gate-d5ec7bb0626569ca"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@b46b16d0 第 461 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L461)

<a id="gate-cb786542ea231dd1"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(InternalStrideA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 402 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L402)

<a id="gate-09baca4f257a35c4"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 462 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L462)

<a id="gate-9e622f4a470b9a04"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 444 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L444)

<a id="gate-04d5ef6ab28ad816"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 446 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L446)

<a id="gate-d540e40d1b13b5b6"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@147f5673 第 447 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L447)

<a id="gate-6eaff018fc4aba4c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@71275920 第 447 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L447)

<a id="gate-8bb7b9aaf5105293"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@b46b16d0 第 462 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L462)

<a id="gate-08c96596cc6f24c0"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(InternalStrideB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 403 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L403)

<a id="gate-bedf09b63b90911f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 463 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L463)

<a id="gate-39a6a1c39a2b1f41"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 445 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L445)

<a id="gate-b75e96e29534c0b4"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 447 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L447)

<a id="gate-2d669444b62c9bdf"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@147f5673 第 448 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L448)

<a id="gate-331a1a0505002b8f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@71275920 第 448 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L448)

<a id="gate-0f324a4856c27277"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@b46b16d0 第 463 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L463)

<a id="gate-9d22d38a8cd23fa0"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(InternalStrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 404 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L404)

<a id="gate-87d9b2ef5ffc9b40"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 464 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L464)

<a id="gate-2ad691a0bde5b516"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 446 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L446)

<a id="gate-d1cab3382abc3c3e"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 448 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L448)

<a id="gate-75d8748a2506fd01"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@147f5673 第 449 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L449)

<a id="gate-c7f6595aab1421c6"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@71275920 第 449 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L449)

<a id="gate-90fb36f02b74a107"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@b46b16d0 第 464 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L464)

<a id="gate-464dc9fe21449e9c"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(InternalStrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 405 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L405)

<a id="gate-ab8a1c761356d738"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@e8ecfad7 第 655 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L655)

<a id="gate-fcc6b7995d859091"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [hpc-ops@383b07ad 第 637 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L637)

<a id="gate-8021227418683ea6"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@f3fde583 第 636 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L636)

<a id="gate-e3b9e176b46588ea"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@147f5673 第 640 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L640)

<a id="gate-84cd3f5faa3c9888"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@71275920 第 640 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L640)

<a id="gate-4ac8e5160721c65b"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@b46b16d0 第 655 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L655)

<a id="gate-eb0079f24086575f"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@df18f5e4 第 555 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L555)

<a id="gate-ff2f5990ab4ce125"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `128`。 [cutlass@e8ecfad7 第 453 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L453)

<a id="gate-7f4d889964412f3b"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `128`。 [hpc-ops@383b07ad 第 435 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L435)

<a id="gate-78ef52702cbdc656"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `128`。 [cutlass@f3fde583 第 437 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L437)

<a id="gate-13f3468f2c5c9c83"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `128`。 [cutlass@147f5673 第 438 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L438)

<a id="gate-8030403273961371"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `128`。 [cutlass@71275920 第 438 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L438)

<a id="gate-49e36f46ec3b5e56"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `128`。 [cutlass@b46b16d0 第 453 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L453)

<a id="gate-0b80d59a4380cd3c"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `128`。 [cutlass@df18f5e4 第 394 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L394)

## sm90_gemm_array_tma_warpspecialized_pingpong · `GemmUniversal`

<a id="gate-7edccbfbde4e2d96"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@df18f5e4 第 113 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L113)

<a id="gate-7e69ed9d945b0a2b"></a> `KernelPtrArrayTmaWarpSpecializedPingpong`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L80)

<a id="gate-3e9bd9aae28fd271"></a> `TileScheduler_` 必须满足void 类型条件。 [cutlass@df18f5e4 第 114 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L114)

<a id="gate-442f1ef8a71a1d77"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 77 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L77)

## sm90_gemm_array_tma_warpspecialized_pingpong · `TileSchedulerResponseGetter`

<a id="gate-180cd1b18dc9b160"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L125)

<a id="gate-a1cf9ef3554c3fa4"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 125 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L125)

<a id="gate-7bade000f9bb6e59"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L124)

<a id="gate-8cf4ad7c7ec01ed3"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@147f5673 第 125 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L125)

<a id="gate-0c1533080e8ccc34"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 125 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L125)

<a id="gate-e7e8a97ecbc8f3fa"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@b46b16d0 第 125 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L125)

<a id="gate-0938a411905d6c75"></a> `KernelPtrArrayTmaWarpSpecializedPingpong`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L92)

<a id="gate-14d0ea4781d666de"></a> `KernelPtrArrayTmaWarpSpecializedPingpong`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [hpc-ops@383b07ad 第 92 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L92)

<a id="gate-51003b9d0648aeb5"></a> `KernelPtrArrayTmaWarpSpecializedPingpong`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@f3fde583 第 91 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L91)

<a id="gate-bb5511299b8c5516"></a> `KernelPtrArrayTmaWarpSpecializedPingpong`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@147f5673 第 92 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L92)

<a id="gate-4d5c38d8b11e6c06"></a> `KernelPtrArrayTmaWarpSpecializedPingpong`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@71275920 第 92 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L92)

<a id="gate-24246bd4290de6d6"></a> `KernelPtrArrayTmaWarpSpecializedPingpong`、`typename CollectiveMainloop_::DispatchPolicy::Schedule` 必须满足“为后者的基类”。 [cutlass@b46b16d0 第 92 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L92)

<a id="gate-256ef50c5e079f99"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（同时满足：（`IsGroupedGemmKernel` 必须为真）；（`GroupScheduler`、`TileScheduler_` 必须满足“为后者的基类”））。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L130)

<a id="gate-1e753b20992e9c27"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L89)

<a id="gate-d10ba190b03197f5"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 89 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L89)

<a id="gate-1f84f8db93f96d08"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L88)

<a id="gate-e14ea3d225de59fd"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@147f5673 第 89 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L89)

<a id="gate-a3b8b726b9066fe2"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L89)

<a id="gate-d57698389edca3d8"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@b46b16d0 第 89 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L89)

## sm90_gemm_tma · `::operator()`

<a id="gate-2ac53566b0fbdb97"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 220 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L220)

<a id="gate-48189f7283f693ed"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L213)

<a id="gate-46c2c70587c6b6e7"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 213 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L213)

<a id="gate-54913971a8f8d2be"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L211)

<a id="gate-a017c51030919f9e"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@71275920 第 213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L213)

<a id="gate-d6fd26a2c07c9d10"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 221 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L221)

<a id="gate-420d9f40f98b02a9"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L214)

<a id="gate-e45b6357893a1850"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 214 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L214)

<a id="gate-651976227b774742"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L212)

<a id="gate-ee1e1bc1b7943f6e"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@71275920 第 214 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L214)

<a id="gate-639db4a32f7c54d2"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 222 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L222)

<a id="gate-4c2efcb91fc961cc"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L215)

<a id="gate-291872ef966995e1"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 215 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L215)

<a id="gate-caf74851061f6312"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L213)

<a id="gate-e0da0e5031444966"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 215 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L215)

<a id="gate-5d5718242b732ab3"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 223 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L223)

<a id="gate-4f9023664c4ecce6"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L216)

<a id="gate-85b7babaa6ab7111"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 216 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L216)

<a id="gate-391d77b7102436b8"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L214)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
