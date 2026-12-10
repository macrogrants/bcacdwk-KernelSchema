# SM90 gemm · 编译时的形状与类型条件（13）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_gemm_warpspecialized_cooperative · `GemmUniversal`

<a id="gate-765f6ec1ad39f7f2"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L106)

<a id="gate-9b1d12223367a024"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@71275920 第 107 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L107)

<a id="gate-e229144b4610d008"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@b46b16d0 第 107 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L107)

## sm90_gemm_warpspecialized_pingpong · `::operator()`

<a id="gate-6998f1357011d348"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 266 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L266)

<a id="gate-bcff88ded19d4f98"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 282 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L282)

<a id="gate-92c08a78d957ed53"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 280 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L280)

<a id="gate-fe6cc876d454a280"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 278 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L278)

<a id="gate-dfa0d4d2ddb377b1"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@71275920 第 280 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L280)

<a id="gate-ad18a17ca0c6285b"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@b46b16d0 第 282 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L282)

<a id="gate-c7b0a933c7f2e592"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 267 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L267)

<a id="gate-85107120f343d11e"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 283 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L283)

<a id="gate-f9b8cef92aaf72c0"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 281 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L281)

<a id="gate-05b9d25fb9774c00"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 279 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L279)

<a id="gate-3ede2e2f2039e398"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@71275920 第 281 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L281)

<a id="gate-8f638697ac9b7b45"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@b46b16d0 第 283 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L283)

<a id="gate-6af5b396e750f071"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 268 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L268)

<a id="gate-be2a398e44503d0e"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L284)

<a id="gate-13a63f8b5645f9cd"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 282 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L282)

<a id="gate-6e24da044e01dd88"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L280)

<a id="gate-e216fe9dc65fa1c4"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 282 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L282)

<a id="gate-9e1863730698e59f"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@b46b16d0 第 284 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L284)

<a id="gate-7b7d4c3cb41b159c"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 269 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L269)

<a id="gate-e2430846575d1c1c"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L285)

<a id="gate-78558d98ebb12f16"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 283 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L283)

<a id="gate-fbf720282a76f1bb"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 281 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L281)

<a id="gate-538971286ff9e187"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 283 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L283)

<a id="gate-be974bc7dd4ccacd"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@b46b16d0 第 285 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L285)

## sm90_gemm_warpspecialized_pingpong · `GemmUniversal`

<a id="gate-183bc63e52e84194"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cute-gemm@37f3a01e 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L99)

<a id="gate-5ef7559a7d88af0a"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L102)

<a id="gate-49287c2681ae27d8"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [hpc-ops@383b07ad 第 102 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L102)

<a id="gate-961637912a7c9e99"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L100)

<a id="gate-82bf76bc96475235"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@71275920 第 102 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L102)

<a id="gate-e353cf69335acf9d"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@b46b16d0 第 102 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L102)

<a id="gate-f75b540552652da0"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cute-gemm@37f3a01e 第 88 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L88)

<a id="gate-d73b2fd63c87d8e8"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L91)

<a id="gate-ccc6a9d392290606"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 91 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L91)

<a id="gate-189ac031eeaf43d3"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L89)

<a id="gate-b752a6ae049f8818"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 91 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L91)

<a id="gate-40300defbd02f9a4"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@b46b16d0 第 91 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L91)

<a id="gate-942f8f70ef4af229"></a> `NumMmaWarpGroups` 必须等于 `2`。 [cute-gemm@37f3a01e 第 114 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L114)

<a id="gate-573cd6f9293d1087"></a> `NumMmaWarpGroups` 必须等于 `2`。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L117)

<a id="gate-2bee2d9b7dc8b336"></a> `NumMmaWarpGroups` 必须等于 `2`。 [hpc-ops@383b07ad 第 117 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L117)

<a id="gate-796601ccb16d9a74"></a> `NumMmaWarpGroups` 必须等于 `2`。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L115)

<a id="gate-d3b3f048c7c3eed1"></a> `NumMmaWarpGroups` 必须等于 `2`。 [cutlass@71275920 第 117 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L117)

<a id="gate-049d17ff64962db5"></a> `NumMmaWarpGroups` 必须等于 `2`。 [cutlass@b46b16d0 第 117 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L117)

<a id="gate-a9bc017041183cf8"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cute-gemm@37f3a01e 第 113 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L113)

<a id="gate-8f6a84022e3b7649"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L116)

<a id="gate-e92f8a36d1df2713"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [hpc-ops@383b07ad 第 116 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L116)

<a id="gate-a2ffb5053e4054df"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L114)

<a id="gate-d4100b2a71034a78"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@71275920 第 116 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L116)

<a id="gate-0b416b312fce524e"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@b46b16d0 第 116 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L116)

<a id="gate-29068450458c9663"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 71 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L71)

<a id="gate-d8e766ffae72f755"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L74)

<a id="gate-36ac795869f739b8"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 74 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L74)

<a id="gate-6eb8b5e58bd35de1"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L72)

<a id="gate-2d63769e3161fe6c"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L74)

<a id="gate-fdd1134d842a3efa"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@b46b16d0 第 74 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L74)

<a id="gate-79fd65436d37dd0a"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cute-gemm@37f3a01e 第 108 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L108)

<a id="gate-b869ef634fec1f68"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L111)

<a id="gate-0c704fe19e05cd22"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [hpc-ops@383b07ad 第 111 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L111)

<a id="gate-97fb398e4333c7d6"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L109)

<a id="gate-f0b725f9f3931223"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@71275920 第 111 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L111)

<a id="gate-4ca3c6563e448de3"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@b46b16d0 第 111 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L111)

## sm90_pipeline · `PipelineTmaAsync`

<a id="gate-90d5800e39fb1729"></a> `cluster_size` 最大为 `MaxClusterSize`。 [cute-gemm@37f3a01e 第 262 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L262)

<a id="gate-53b618fb8cbac4c5"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 337 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L337)

<a id="gate-ebcb087db1130e7b"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 336 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L336)

<a id="gate-b611de92a8698f68"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 338 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L338)

<a id="gate-3b2e5d5d604ac7e5"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 337 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L337)

## sm90_pipeline · `PipelineTmaStore`

<a id="gate-f941f82a9a56eba8"></a> `Stages_` 必须大于 `0`。 [cute-gemm@37f3a01e 第 514 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L514)

<a id="gate-679f82883ef8c0ca"></a> `Stages_` 必须大于 `0`。 [cutlass@f3fde583 第 658 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L658)

<a id="gate-76329cb915783215"></a> `Stages_` 必须大于 `0`。 [cutlass@df18f5e4 第 620 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L620)

<a id="gate-831ef4936e172226"></a> `UnacquiredStages_` 最小为 `0`。 [cute-gemm@37f3a01e 第 515 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L515)

<a id="gate-897d17ebbfe4c618"></a> `UnacquiredStages_` 最小为 `0`。 [cutlass@f3fde583 第 659 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L659)

<a id="gate-d95cb2740bdff738"></a> `UnacquiredStages_` 最小为 `0`。 [cutlass@df18f5e4 第 621 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L621)

## sm90_pipeline · `ThisTemplateParameterExistsOnlyForDependentFalse`

<a id="gate-d0a7a74d155d322d"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 589 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L589)

<a id="gate-dbcae5d23141e710"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 733 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L733)

<a id="gate-071fe7030154d4cc"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 695 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L695)

## sm90_pipeline · `ThreadCategory`

<a id="gate-1c5b6b9d14dda637"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 827 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L827)

<a id="gate-5f2fb6cb8fa558ea"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 1067 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L1067)

<a id="gate-317c72e6635e180f"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 787 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L787)

<a id="gate-52578b6cc585f4ba"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 1025 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L1025)

## sm90_tile_scheduler_group · `PersistentTileSchedulerSm90Group::to_underlying_arguments`

<a id="gate-d6eb06b7b51d4328"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L161)

<a id="gate-6b8fae15277150c0"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 161 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L161)

<a id="gate-8c5e8b0e2c3d9f84"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L160)

<a id="gate-d74d618d5bed6ced"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 160 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L160)

<a id="gate-e1075ce401d7e77d"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L160)

<a id="gate-7b2caf31e099c4da"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 129 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L129)

<a id="gate-0838a624f957235f"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L160)

<a id="gate-c7ea7aca93ad03a8"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 160 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L160)

<a id="gate-c9afd697a65524a7"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L159)

<a id="gate-4f155fde0a88b776"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 159 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L159)

<a id="gate-a09501e2750a181e"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L159)

<a id="gate-98677413dcd940af"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_group.hpp#L128)

## sm90_tile_scheduler_stream_k · `PersistentTileSchedulerSm90StreamK::to_underlying_arguments`

<a id="gate-9d720fc60168ed04"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 206 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L206)

<a id="gate-8d8b4da425bf9516"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L224)

<a id="gate-9fcba300e554a8e0"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 224 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L224)

<a id="gate-376efb339d95ce2d"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 224 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L224)

<a id="gate-e0ca5568af94b0fd"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 224 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L224)

<a id="gate-724564f6d95a4ed2"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 224 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L224)

<a id="gate-e6300148cd32a387"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L211)

<a id="gate-0c409aa09ca81506"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 205 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L205)

<a id="gate-34d497846cd3afb3"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L223)

<a id="gate-24192b8518c65537"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 223 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L223)

<a id="gate-0705da50d93cf759"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L223)

<a id="gate-945ff1a8078a0959"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 223 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L223)

<a id="gate-f303dc196f1a1f81"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 223 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L223)

<a id="gate-ef0595a2154cb998"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 210 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_tile_scheduler_stream_k.hpp#L210)

## sm90_visitor_gated_act · `Sm90GatedActivation::ConsumerStoreCallbacks::visit`

<a id="gate-0c585ee09c460eb8"></a> `FragmentSize` 可被 `4` 整除。 [cutlass@e8ecfad7 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/sm90_visitor_gated_act.hpp#L202)

## sm90_visitor_gated_act · `Sm90GatedActivation::to_output_shape`

<a id="gate-3910e820ea16ff21"></a> `CUTE_STATIC_V(rank<0>(shape))` 必须等于 `3`。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/sm90_visitor_gated_act.hpp#L96)

## wgmma_sm90 · `::gemm_device`

<a id="gate-1602cff55817d9c3"></a> `tCgC 的 mode 1 长度` 必须等于 `A 的消费分片的 mode 1 长度`。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/hopper/wgmma_sm90.cu#L168)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
