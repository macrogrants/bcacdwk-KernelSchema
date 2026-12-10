# SM90 gemm · 编译时的形状与类型条件（11）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_gemm_tma_warpspecialized_cooperative · `::operator()`

<a id="gate-b2219f1ba1ecab0b"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`size(TiledMma{})` 必须等于 `256`。 [cute-gemm@37f3a01e 第 307 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L307)

<a id="gate-0c7a9956aefeda5d"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cute-gemm@37f3a01e 第 308 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L308)

<a id="gate-47ccd092f56792e3"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@e8ecfad7 第 373 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L373)

<a id="gate-9558f534a5e48028"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [hpc-ops@383b07ad 第 371 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L371)

<a id="gate-a1c7a466dc3dcaf7"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@f3fde583 第 357 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L357)

<a id="gate-fbd51651b9513ddf"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@71275920 第 371 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L371)

<a id="gate-6a26a144c58e8ba3"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@b46b16d0 第 373 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L373)

<a id="gate-34a575960f72588f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`size<0>(TileShape{})` 最小为 `128`。 [cutlass@df18f5e4 第 337 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L337)

## sm90_gemm_tma_warpspecialized_cooperative · `GemmUniversal`

<a id="gate-513251a101c45064"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cute-gemm@37f3a01e 第 97 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L97)

<a id="gate-0c7585dffb196a36"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L98)

<a id="gate-567749477a91a750"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 98 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L98)

<a id="gate-9eaa49324f526d3a"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L98)

<a id="gate-4e089d6c1e784ba2"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 98 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L98)

<a id="gate-cde50a336201d53d"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@b46b16d0 第 98 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L98)

<a id="gate-1b006628aa6526b5"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@df18f5e4 第 98 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L98)

<a id="gate-4979f03e15fcdf60"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 71 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L71)

<a id="gate-b2349c7195db1768"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 72 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L72)

<a id="gate-3dae1f4a23ed60e2"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 72 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L72)

<a id="gate-3f1a2fdbb052bcc4"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L72)

<a id="gate-5d01a5c0456f9dc3"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 72 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L72)

<a id="gate-eca192f346c96988"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@b46b16d0 第 72 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L72)

<a id="gate-76c9a247e5297ee2"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 72 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L72)

## sm90_gemm_tma_warpspecialized_pingpong · `::operator()`

<a id="gate-ba19f91186d66e09"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 305 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L305)

<a id="gate-56d3c24e2c50b3fd"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 371 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L371)

<a id="gate-dc42e9278a28d39d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 369 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L369)

<a id="gate-cbac5040084108cb"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 368 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L368)

<a id="gate-311214519cfb5e88"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@71275920 第 370 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L370)

<a id="gate-cd6411bb862e2614"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@b46b16d0 第 371 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L371)

<a id="gate-365282189d0d5864"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 345 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L345)

<a id="gate-fbbe7ded4fb4de47"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 306 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L306)

<a id="gate-b378a9287b57b0f1"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 372 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L372)

<a id="gate-52e32a1e4294c01d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 370 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L370)

<a id="gate-1b4fc7473ad88c57"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 369 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L369)

<a id="gate-e1672f3760125437"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@71275920 第 371 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L371)

<a id="gate-577fb41b37b73629"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@b46b16d0 第 372 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L372)

<a id="gate-1d045837275a8aa1"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 346 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L346)

<a id="gate-674681bb7f39c74b"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 307 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L307)

<a id="gate-c5d2559b97ae612d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 373 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L373)

<a id="gate-61e6571f003c1dda"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 371 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L371)

<a id="gate-1cb3a9b8f12d4660"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 370 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L370)

<a id="gate-f967e883575e0d15"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 372 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L372)

<a id="gate-e7574ef36a151edc"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@b46b16d0 第 373 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L373)

<a id="gate-95af6ea06bd89486"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 347 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L347)

<a id="gate-c14336edaa12b964"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 308 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L308)

<a id="gate-657a577454cecb2d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 374 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L374)

<a id="gate-09eff02f91c8952b"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 372 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L372)

<a id="gate-8c4394cb29b0084b"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 371 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L371)

<a id="gate-f941279e38b421e5"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 373 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L373)

<a id="gate-2ec96a55277ed58d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@b46b16d0 第 374 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L374)

<a id="gate-bd0cc629f19eb37e"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 348 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L348)

<a id="gate-b30a54729955a8b0"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cute-gemm@37f3a01e 第 427 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L427)

<a id="gate-c65b54f934dceb10"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@e8ecfad7 第 542 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L542)

<a id="gate-2c30b62e8eb6857b"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [hpc-ops@383b07ad 第 540 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L540)

<a id="gate-e4c6520b2f70f77f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@f3fde583 第 539 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L539)

<a id="gate-e937971549cfb954"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@71275920 第 541 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L541)

<a id="gate-68ecd5d89d428593"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@b46b16d0 第 542 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L542)

<a id="gate-15b74ab4f41fd3d7"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@df18f5e4 第 470 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L470)

## sm90_gemm_tma_warpspecialized_pingpong · `GemmUniversal`

<a id="gate-50aa0adfae2dc4bf"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cute-gemm@37f3a01e 第 99 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L99)

<a id="gate-b262c2131edb723b"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@e8ecfad7 第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L105)

<a id="gate-3c5adf1641c7f73e"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [hpc-ops@383b07ad 第 105 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L105)

<a id="gate-7050e60edd563c62"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@f3fde583 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L105)

<a id="gate-fdceddb567ec4bd8"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@71275920 第 105 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L105)

<a id="gate-ef32c7c754e2737c"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@b46b16d0 第 105 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L105)

<a id="gate-9cfe502ac2303115"></a> `TileScheduler_`、`StreamKScheduler` 必须不满足“类型相同”。 [cutlass@df18f5e4 第 105 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L105)

<a id="gate-7654f7a7ccfadc1f"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cute-gemm@37f3a01e 第 88 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L88)

<a id="gate-29976d13cd75e1b8"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L94)

<a id="gate-92b23985c8071817"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 94 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L94)

<a id="gate-43a9231530fbe040"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L94)

<a id="gate-56fd63a630692d23"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 94 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L94)

<a id="gate-750f9b28f4e3507b"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@b46b16d0 第 94 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L94)

<a id="gate-55a1620eb2867968"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@df18f5e4 第 94 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L94)

<a id="gate-6ba64ce0574a21a2"></a> `MaxThreadsPerBlock` 必须等于 `384`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L140)

<a id="gate-59ee6e93780fad6d"></a> `MaxThreadsPerBlock` 必须等于 `384`。 [hpc-ops@383b07ad 第 140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L140)

<a id="gate-9ccb6b6b696b980d"></a> `MaxThreadsPerBlock` 必须等于 `384`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L140)

<a id="gate-ac2b80bdbd8ab62b"></a> `MaxThreadsPerBlock` 必须等于 `384`。 [cutlass@71275920 第 140 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L140)

<a id="gate-a1fb9d90669cd29c"></a> `MaxThreadsPerBlock` 必须等于 `384`。 [cutlass@b46b16d0 第 140 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L140)

<a id="gate-2749ae59382755a7"></a> `MaxThreadsPerBlock` 必须等于 `384`。 [cutlass@df18f5e4 第 125 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L125)

<a id="gate-afccf43a37288323"></a> `NumMMAThreads` 必须等于 `128`。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L139)

<a id="gate-e44666d58f31f4f9"></a> `NumMMAThreads` 必须等于 `128`。 [hpc-ops@383b07ad 第 139 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L139)

<a id="gate-97049f33aaa46da5"></a> `NumMMAThreads` 必须等于 `128`。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L139)

<a id="gate-210ca87dd0092acf"></a> `NumMMAThreads` 必须等于 `128`。 [cutlass@71275920 第 139 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L139)

<a id="gate-f66fc7d79c7f3a95"></a> `NumMMAThreads` 必须等于 `128`。 [cutlass@b46b16d0 第 139 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L139)

<a id="gate-3b60691f34faa02b"></a> `NumMMAThreads` 必须等于 `128`。 [cutlass@df18f5e4 第 124 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L124)

<a id="gate-cd94182d0f5a864e"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 72 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L72)

<a id="gate-293bd7729616e93b"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L76)

<a id="gate-082c0c1c2f334817"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 76 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L76)

<a id="gate-9dae8a48d4ee25ed"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L76)

<a id="gate-d412c1bc9226fd03"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 76 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L76)

<a id="gate-65648e06df3fe81b"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@b46b16d0 第 76 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L76)

<a id="gate-131b60ada1e93c14"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 76 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L76)

## sm90_gemm_tma_warpspecialized_with_prefetch · `::operator()`

<a id="gate-ba7aae5f2f73d346"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L391)

<a id="gate-13a68a0bde06f19c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 391 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L391)

<a id="gate-532383e2b16b4a3b"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@73c59c05 第 391 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L391)

<a id="gate-f182649a80e80d94"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@71275920 第 391 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L391)

<a id="gate-f8b4abd6ec836c69"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 391 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L391)

<a id="gate-6616977d2b29a847"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 392 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L392)

<a id="gate-ac177808bc0c82b7"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 392 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L392)

<a id="gate-6ba553cea594f7b1"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@73c59c05 第 392 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L392)

<a id="gate-05f24eac20ce93f4"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@71275920 第 392 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L392)

<a id="gate-1ad583533c939618"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 392 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L392)

<a id="gate-945812bd12fbd6f4"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 393 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L393)

<a id="gate-af1f471d416e7dc2"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 393 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L393)

<a id="gate-9116ebe39583c66f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@73c59c05 第 393 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L393)

<a id="gate-11b62f23d559fd26"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 393 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L393)

<a id="gate-43cb945d648df150"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 393 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L393)

<a id="gate-c2b289d093bf1b19"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 394 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L394)

<a id="gate-d13f5fdfae7f6bcf"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 394 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L394)

<a id="gate-608a78601485679b"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@73c59c05 第 394 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L394)

<a id="gate-b2c9ea82c93994cf"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 394 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L394)

<a id="gate-7e7d6592ba54cfe0"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 394 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L394)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
