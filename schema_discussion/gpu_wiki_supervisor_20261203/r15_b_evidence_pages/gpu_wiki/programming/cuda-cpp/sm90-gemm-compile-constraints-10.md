# SM90 gemm · 编译时的形状与类型条件（10）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_gemm_tma · `::operator()`

<a id="gate-3cc6fc5e2e2c1e76"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 216 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L216)

## sm90_gemm_tma · `GemmUniversal`

<a id="gate-2749123e979fca80"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cute-gemm@37f3a01e 第 98 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L98)

<a id="gate-080b3c67f7abd2ce"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L91)

<a id="gate-a640aa759437ac52"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 91 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L91)

<a id="gate-875152f0ddd16fd1"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L89)

<a id="gate-473fd2b5e99a732d"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 91 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L91)

<a id="gate-ebb341c219a2980e"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 108 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L108)

<a id="gate-16032fca7cd97a3c"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L101)

<a id="gate-a00d16680efccb2b"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 101 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L101)

<a id="gate-3c49675e86ef8dee"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L99)

<a id="gate-9864c9fdb360e1a6"></a> `ElementAccumulator`、`typename CollectiveEpilogue::ElementAccumulator` 必须满足“类型相同”。 [cutlass@71275920 第 101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L101)

<a id="gate-637e6882cd9ac5a1"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L111)

<a id="gate-e9cd9eedf56e8623"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L104)

<a id="gate-2183dc4cbb7ee4a8"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 104 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L104)

<a id="gate-e563edabe05c8257"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L102)

<a id="gate-86ef8e85e4fc2d61"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@71275920 第 104 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L104)

<a id="gate-91146ad2928286ad"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 82 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L82)

<a id="gate-d9355430b7a56697"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 73 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L73)

<a id="gate-e633bfff4fc80753"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 73 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L73)

<a id="gate-804406020b587647"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L71)

<a id="gate-10d5d6985bad5e02"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 73 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L73)

## sm90_gemm_tma_warpspecialized · `::operator()`

<a id="gate-4be6f3f6d1a5a6aa"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideA{})` 必须等于 `3`）。 [cutlass@e8ecfad7 第 376 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L376)

<a id="gate-2b11eb0705f63bf8"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideA{})` 必须等于 `3`）。 [hpc-ops@383b07ad 第 376 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L376)

<a id="gate-a7a5105e0883ce70"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideA{})` 必须等于 `3`）。 [cutlass@f3fde583 第 376 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L376)

<a id="gate-845a5d40f69d9adf"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideA{})` 必须等于 `3`）。 [cutlass@71275920 第 376 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L376)

<a id="gate-1875e754b5e93ced"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideA{})` 必须等于 `3`）。 [cutlass@df18f5e4 第 374 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L374)

<a id="gate-0f3c3d91b74009d9"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideB{})` 必须等于 `3`）。 [cutlass@e8ecfad7 第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L377)

<a id="gate-c7d9ae071085cfcf"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideB{})` 必须等于 `3`）。 [hpc-ops@383b07ad 第 377 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L377)

<a id="gate-ac7e01069ba052e3"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideB{})` 必须等于 `3`）。 [cutlass@f3fde583 第 377 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L377)

<a id="gate-203a0b95b7d91af5"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideB{})` 必须等于 `3`）。 [cutlass@71275920 第 377 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L377)

<a id="gate-bdb775d132d76903"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideB{})` 必须等于 `3`）。 [cutlass@df18f5e4 第 375 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L375)

<a id="gate-9551faf780a803f2"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideC{})` 必须等于 `3`）。 [cutlass@e8ecfad7 第 378 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L378)

<a id="gate-304a70d102ba2129"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideC{})` 必须等于 `3`）。 [hpc-ops@383b07ad 第 378 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L378)

<a id="gate-59ec16f6121beae7"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideC{})` 必须等于 `3`）。 [cutlass@f3fde583 第 378 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L378)

<a id="gate-f252ebe6791645bd"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideC{})` 必须等于 `3`）。 [cutlass@71275920 第 378 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L378)

<a id="gate-c2eb2a35937e639c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideC{})` 必须等于 `3`）。 [cutlass@df18f5e4 第 376 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L376)

<a id="gate-acc7bdb6d6bdf9ac"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideD{})` 必须等于 `3`）。 [cutlass@e8ecfad7 第 379 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L379)

<a id="gate-d10e6ce18786b7b7"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideD{})` 必须等于 `3`）。 [hpc-ops@383b07ad 第 379 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L379)

<a id="gate-cb290c9c97d7daf6"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideD{})` 必须等于 `3`）。 [cutlass@f3fde583 第 379 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L379)

<a id="gate-5ac36f47795ca304"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideD{})` 必须等于 `3`）。 [cutlass@71275920 第 379 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L379)

<a id="gate-711f1d4b7b25b85d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，以下任选一项：（`IsConvProblemShape` 必须为真）；（`rank(StrideD{})` 必须等于 `3`）。 [cutlass@df18f5e4 第 377 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L377)

<a id="gate-98bfaa128a7ca96f"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 318 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L318)

<a id="gate-a411374b2e1d76be"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 319 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L319)

<a id="gate-7dad1b4a02a41932"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 320 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L320)

<a id="gate-784cd1888e69a276"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 321 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L321)

<a id="gate-d7e87ee1e8fa7a4e"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cute-gemm@37f3a01e 第 338 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L338)

<a id="gate-053245095d1901aa"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@e8ecfad7 第 398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L398)

<a id="gate-c17512cb31945ec5"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [hpc-ops@383b07ad 第 398 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L398)

<a id="gate-ecb0438ebe6228e2"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@f3fde583 第 398 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L398)

<a id="gate-aa1ce5bcaa4a02a0"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@71275920 第 398 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L398)

<a id="gate-8594a51e4ada6f5c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@df18f5e4 第 396 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L396)

## sm90_gemm_tma_warpspecialized · `GemmUniversal`

<a id="gate-5d312273a5533982"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cute-gemm@37f3a01e 第 87 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L87)

<a id="gate-01738f0f12b2b685"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-811649a9aadc3f3e"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 100 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-ea896ece1212d499"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-0364a323a64122bf"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-ffd890d8a8abb786"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@df18f5e4 第 100 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-da2f66bd967f7851"></a> 以下任选一项：（`IsConvProblemShape` 必须为真）；（以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`））。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L82)

<a id="gate-862f5b7a8a668cbb"></a> 以下任选一项：（`IsConvProblemShape` 必须为真）；（以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`））。 [hpc-ops@383b07ad 第 82 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L82)

<a id="gate-f718436aad1cbe63"></a> 以下任选一项：（`IsConvProblemShape` 必须为真）；（以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`））。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L82)

<a id="gate-ec53b100e3ef8bbd"></a> 以下任选一项：（`IsConvProblemShape` 必须为真）；（以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`））。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L82)

<a id="gate-090c4db6b61c7d75"></a> 以下任选一项：（`IsConvProblemShape` 必须为真）；（以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`））。 [cutlass@df18f5e4 第 82 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L82)

<a id="gate-b2979fad4e3ff88d"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 98 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L98)

<a id="gate-945ce72d9e46f669"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L111)

<a id="gate-9b6e5acf989173b1"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 111 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L111)

<a id="gate-69fb627687b9d081"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L111)

<a id="gate-359f419c68b1f575"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@71275920 第 111 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L111)

<a id="gate-a465b1e852dfca5b"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 111 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L111)

<a id="gate-36521c4d3f32213c"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 71 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L71)

## sm90_gemm_tma_warpspecialized_cooperative · `::operator()`

<a id="gate-209b1eebfdaab182"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMMAThreads` 必须等于 `256`。 [cutlass@e8ecfad7 第 372 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L372)

<a id="gate-4bd0b6cc3ad9a809"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMMAThreads` 必须等于 `256`。 [hpc-ops@383b07ad 第 370 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L370)

<a id="gate-47813addcbceb3b0"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMMAThreads` 必须等于 `256`。 [cutlass@f3fde583 第 356 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L356)

<a id="gate-66c3b6ab707ede1c"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMMAThreads` 必须等于 `256`。 [cutlass@71275920 第 370 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L370)

<a id="gate-643a3ca0b1a9e218"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMMAThreads` 必须等于 `256`。 [cutlass@b46b16d0 第 372 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L372)

<a id="gate-092b599bc60279ca"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`NumMMAThreads` 必须等于 `256`。 [cutlass@df18f5e4 第 336 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L336)

<a id="gate-802bb50a37c25a61"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 311 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L311)

<a id="gate-491c060f0d1e169d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 376 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L376)

<a id="gate-af98d5545b17c9ad"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 374 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L374)

<a id="gate-5681b7e97af37fd4"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 360 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L360)

<a id="gate-fa24416f853146fc"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@71275920 第 374 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L374)

<a id="gate-270f91f27c3fc6f4"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@b46b16d0 第 376 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L376)

<a id="gate-a33691e7d05abca3"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 340 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L340)

<a id="gate-313420f095a200ef"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 312 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L312)

<a id="gate-82009e2f5c212915"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L377)

<a id="gate-3fbad109d935d9fc"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 375 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L375)

<a id="gate-6167af3af26b09cc"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 361 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L361)

<a id="gate-387749cbf3e85d56"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@71275920 第 375 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L375)

<a id="gate-11cb6983dcbabec0"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@b46b16d0 第 377 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L377)

<a id="gate-fa6e7fb1768c0c7f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 341 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L341)

<a id="gate-8296a6f3222bd5c4"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 313 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L313)

<a id="gate-f55478c6211fac9f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 378 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L378)

<a id="gate-3d10aec48fb5318a"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 376 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L376)

<a id="gate-aa80951212b224e9"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 362 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L362)

<a id="gate-e7c2252a0b04542d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 376 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L376)

<a id="gate-f87ed703bc08f893"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@b46b16d0 第 378 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L378)

<a id="gate-ff5f17e4970f0164"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@df18f5e4 第 342 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L342)

<a id="gate-ddb8df95d92cef2b"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 314 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L314)

<a id="gate-aa39b931ba009077"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 379 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L379)

<a id="gate-e2ac6f86750e79da"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 377 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L377)

<a id="gate-61d265af1aa1f385"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 363 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L363)

<a id="gate-9c8a6e08c0716bd5"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 377 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L377)

<a id="gate-dc313cdd3888247d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@b46b16d0 第 379 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L379)

<a id="gate-7a0286d60d6d055f"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@df18f5e4 第 343 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L343)

<a id="gate-3ce567b4d2817b3c"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cute-gemm@37f3a01e 第 431 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L431)

<a id="gate-a5d9a3b910db752d"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@e8ecfad7 第 550 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L550)

<a id="gate-01da0b31b8ed1422"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [hpc-ops@383b07ad 第 548 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L548)

<a id="gate-ec174df35579d724"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@f3fde583 第 534 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L534)

<a id="gate-d14810c3621807c2"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@71275920 第 548 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L548)

<a id="gate-143364f2e159c851"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@b46b16d0 第 550 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L550)

<a id="gate-2b2fc51e1cd47682"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@df18f5e4 第 468 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L468)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
