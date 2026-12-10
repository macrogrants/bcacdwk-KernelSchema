# SM90 gemm · 编译时的形状与类型条件（12）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_gemm_tma_warpspecialized_with_prefetch · `::operator()`

<a id="gate-5b2156508004935e"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@e8ecfad7 第 411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L411)

<a id="gate-a127ed8cf90bf3d1"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@f3fde583 第 411 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L411)

<a id="gate-eeb9489d7f13e2a6"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@73c59c05 第 411 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L411)

<a id="gate-4e37b86ea073cc68"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@71275920 第 411 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L411)

<a id="gate-7903efa333b93ea1"></a> 当 `编译分支 ! defined(ENABLE_SM90_KERNEL_LEVEL)，前项的 else 分支` 生效时，`tuple_size_v<decltype(load_inputs)>` 最小为 `2`。 [cutlass@df18f5e4 第 411 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L411)

## sm90_gemm_tma_warpspecialized_with_prefetch · `GemmUniversal`

<a id="gate-702ab49931fbfb66"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L100)

<a id="gate-1a672fea623c47a3"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L100)

<a id="gate-361fed858757efc5"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@73c59c05 第 100 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L100)

<a id="gate-859f4cb89f710d7f"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L100)

<a id="gate-3d705c9a7fba6b7f"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@df18f5e4 第 100 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L100)

<a id="gate-c43c571a7bc3aeb8"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 111 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L111)

<a id="gate-6da9712d2adf3343"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L111)

<a id="gate-ce9b132f47435c4e"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@73c59c05 第 111 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L111)

<a id="gate-dc3f5c5a5864c0e0"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@71275920 第 111 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L111)

<a id="gate-5222c0cccb795944"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 111 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L111)

<a id="gate-edf4e1a3709a13a5"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L80)

<a id="gate-6110cdb61a1d54fb"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L80)

<a id="gate-688bec985aecf37e"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@73c59c05 第 80 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L80)

<a id="gate-180d7fc0957b7d42"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L80)

<a id="gate-0deacd759ce49d9e"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L80)

## sm90_gemm_warpspecialized · `::operator()`

<a id="gate-b669205b6c8cb60c"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 289 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L289)

<a id="gate-6fef545b57d1bca2"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L293)

<a id="gate-22c8d3016ccf1a31"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 293 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L293)

<a id="gate-14659b3a3c76a0f4"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 291 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L291)

<a id="gate-3725d39028dbec4e"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@71275920 第 293 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L293)

<a id="gate-487b3a320d511342"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 290 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L290)

<a id="gate-c0f0442ba8838208"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 294 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L294)

<a id="gate-d48c6147d5d16e15"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 294 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L294)

<a id="gate-fd8eb633a0172582"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 292 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L292)

<a id="gate-18b88cc88ed1d203"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@71275920 第 294 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L294)

<a id="gate-be309d405d057981"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 291 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L291)

<a id="gate-e11afd7cc9f1a42d"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 295 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L295)

<a id="gate-bbfe238d6ae3ce55"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 295 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L295)

<a id="gate-21b0f594c79c16df"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 293 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L293)

<a id="gate-a2243de5f240a1b2"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 295 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L295)

<a id="gate-60028f91b8d01c56"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 292 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L292)

<a id="gate-426621f03ff9705f"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 296 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L296)

<a id="gate-8e17f3a862551b84"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 296 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L296)

<a id="gate-e1a3e5eee42acc75"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 294 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L294)

<a id="gate-31b2b5b965a0d3ec"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 296 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L296)

## sm90_gemm_warpspecialized · `GemmUniversal`

<a id="gate-0545654c784070e1"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cute-gemm@37f3a01e 第 85 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L85)

<a id="gate-671e6bcbbaea74f4"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L89)

<a id="gate-2d514d8015949a67"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 89 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L89)

<a id="gate-9d47c55f73d9c4d3"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L87)

<a id="gate-bf3e5e64d899bce3"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 89 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L89)

<a id="gate-39e365a126dbf169"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 96 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L96)

<a id="gate-deb63d067f0ebfeb"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L100)

<a id="gate-8485f1c3f12f5df9"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 100 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L100)

<a id="gate-5ea64245928b795a"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L98)

<a id="gate-7413f9beb25ef4de"></a> 以下任选一项：（`TileScheduler_` 必须满足void 类型条件）；（`TileScheduler_`、`PersistentScheduler` 必须满足“类型相同”）。 [cutlass@71275920 第 100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L100)

<a id="gate-01d8a2e80702fe5c"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 69 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L69)

<a id="gate-9f0d19f39092aa41"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L71)

<a id="gate-0cb0bfefa14bfc93"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 71 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L71)

<a id="gate-c155e22898742954"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L69)

<a id="gate-4e5160a53986dec7"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 71 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L71)

## sm90_gemm_warpspecialized · `PipelineStorage`

<a id="gate-7e48ecb516f906e4"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cute-gemm@37f3a01e 第 131 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L131)

<a id="gate-5f6eab16e8068e25"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@e8ecfad7 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L135)

<a id="gate-3d7822f4bef375e5"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [hpc-ops@383b07ad 第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L135)

<a id="gate-b149d2ec47915e83"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L133)

<a id="gate-ded21f93b535f9f3"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@71275920 第 135 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L135)

<a id="gate-5a0dbb99e828bd79"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cute-gemm@37f3a01e 第 126 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L126)

<a id="gate-be8217c8dc83c624"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L130)

<a id="gate-7654609f28da41f1"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [hpc-ops@383b07ad 第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L130)

<a id="gate-f0fde5606b803dd4"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L128)

<a id="gate-954d3b5e33c3f808"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L130)

## sm90_gemm_warpspecialized_cooperative · `::operator()`

<a id="gate-ca6e0a522be244b0"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 258 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L258)

<a id="gate-4075ec9cdb87725c"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 274 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L274)

<a id="gate-1c3cd94c791c16a1"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 272 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L272)

<a id="gate-2458a2a9bc255c9b"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@f3fde583 第 271 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L271)

<a id="gate-17b81b3961ec079f"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@71275920 第 272 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L272)

<a id="gate-2a797dbeaaa4fb05"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideA{})` 必须等于 `3`。 [cutlass@b46b16d0 第 274 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L274)

<a id="gate-2a5a1ff8c52778da"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 259 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L259)

<a id="gate-11c83105caa4101a"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 275 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L275)

<a id="gate-4e2e6289d99b7084"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 273 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L273)

<a id="gate-b75ddf5250734135"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@f3fde583 第 272 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L272)

<a id="gate-951e628aa7538559"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@71275920 第 273 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L273)

<a id="gate-b738f5b48cacc1de"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideB{})` 必须等于 `3`。 [cutlass@b46b16d0 第 275 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L275)

<a id="gate-0ed33fa86ca6b47f"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 260 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L260)

<a id="gate-fdbfc9edf14360ed"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 276 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L276)

<a id="gate-ab447dbaa9d800d1"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 274 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L274)

<a id="gate-8a4acbe997ae6689"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@f3fde583 第 273 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L273)

<a id="gate-15a5c1b733e1bc0b"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@71275920 第 274 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L274)

<a id="gate-390838f91f3b3516"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideC{})` 必须等于 `3`。 [cutlass@b46b16d0 第 276 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L276)

<a id="gate-c52269ac4844e761"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cute-gemm@37f3a01e 第 261 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L261)

<a id="gate-2b5d6ddede673462"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 277 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L277)

<a id="gate-6f0de09c706b278e"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 275 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L275)

<a id="gate-3051ce0635dbfab0"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@f3fde583 第 274 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L274)

<a id="gate-85c1559a680384c4"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@71275920 第 275 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L275)

<a id="gate-ab4a735b320dc6b4"></a> 当 `编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支` 生效时，`rank(StrideD{})` 必须等于 `3`。 [cutlass@b46b16d0 第 277 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L277)

## sm90_gemm_warpspecialized_cooperative · `GemmUniversal`

<a id="gate-34638e4394e01312"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cute-gemm@37f3a01e 第 87 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L87)

<a id="gate-bfd0c08fcc5910b7"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@e8ecfad7 第 88 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L88)

<a id="gate-751148804cc2342a"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [hpc-ops@383b07ad 第 88 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L88)

<a id="gate-3c74ca817b7559af"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@f3fde583 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L87)

<a id="gate-f3a504a0c86d316a"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@71275920 第 88 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L88)

<a id="gate-c70f6334862f7367"></a> `ArchTag::kMinComputeCapability` 最小为 `90`。 [cutlass@b46b16d0 第 88 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L88)

<a id="gate-96c8a05e04716252"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cute-gemm@37f3a01e 第 111 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L111)

<a id="gate-5a213523dfc4491d"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L112)

<a id="gate-86fc93db0de927a4"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [hpc-ops@383b07ad 第 112 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L112)

<a id="gate-f0d08e74204a4a4d"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@f3fde583 第 111 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L111)

<a id="gate-8019fc99f10c62ef"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@71275920 第 112 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L112)

<a id="gate-33205ae8b6713bf4"></a> 以下任选一项：（`NumWarpGroups` 必须等于 `2`）；（`NumWarpGroups` 必须等于 `3`）。 [cutlass@b46b16d0 第 112 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L112)

<a id="gate-3aa1488a55eab235"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cute-gemm@37f3a01e 第 70 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L70)

<a id="gate-6f0a36bba8fc6f37"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 71 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L71)

<a id="gate-5009a8fb41061a42"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 71 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L71)

<a id="gate-b9d0eb384a5dee9c"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 70 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L70)

<a id="gate-693574fc45744b4d"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 71 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L71)

<a id="gate-e302b278290e9ac5"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@b46b16d0 第 71 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L71)

<a id="gate-63daf22a555a95e0"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cute-gemm@37f3a01e 第 106 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L106)

<a id="gate-e456eb276e38447a"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [cutlass@e8ecfad7 第 107 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L107)

<a id="gate-3433ab7aaae7fc02"></a> `size(GmemTiledCopyA{})` 必须等于 `size(GmemTiledCopyB{})`。 [hpc-ops@383b07ad 第 107 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L107)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
