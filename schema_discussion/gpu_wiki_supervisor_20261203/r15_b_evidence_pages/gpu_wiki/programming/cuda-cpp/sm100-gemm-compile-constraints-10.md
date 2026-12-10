# SM100 gemm · 编译时的形状与类型条件（10）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_pipeline · `PipelineUmmaAsync::producer_try_acquire`

<a id="gate-f57510f86fcb54f2"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 172 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L172)

## sm100_pipeline · `PipelineUmmaConsumerAsync::producer_try_acquire`

<a id="gate-61a25b845ed89b15"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 804 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L804)

<a id="gate-e5407a3b6427d352"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 741 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L741)

## sm100_sparse_gemm_tma_warpspecialized · `::operator()`

<a id="gate-0998d11df47fb24a"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 458 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L458)

<a id="gate-232da25b51c14fa3"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 458 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L458)

<a id="gate-5f42778690efded1"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 458 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L458)

## sm100_sparse_gemm_tma_warpspecialized · `GemmUniversal`

<a id="gate-e0338db040c5c736"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L106)

<a id="gate-6c6413bb54c3cfcd"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 106 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L106)

<a id="gate-365a9780946f13a2"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L106)

<a id="gate-c94aa86ef7a3f9f0"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L106)

<a id="gate-8c14188318dd46d8"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L83)

<a id="gate-c4dec93c2a19c210"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 83 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L83)

<a id="gate-bb3ec5913efedc91"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L83)

<a id="gate-de8678c55f26e929"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 83 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L83)

## sm100_sparse_gemm_tma_warpspecialized · `TensorStorage`

<a id="gate-0100645584ea8bf3"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L219)

## sm100_static_tile_scheduler · `StaticPersistentTileScheduler100::to_underlying_arguments`

<a id="gate-aefe28628acbaf9c"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L152)

<a id="gate-31eeef98247de26e"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L182)

<a id="gate-499c4956efe0ed71"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 142 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L142)

<a id="gate-c51c5de33dc1fe8f"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 172 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L172)

<a id="gate-77e89b6754e111d4"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L142)

<a id="gate-99548f297108cf22"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L172)

<a id="gate-38a9eb00368d2de7"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L151)

<a id="gate-3d65da84bf5cffba"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L181)

<a id="gate-f5bf683df0074217"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L141)

<a id="gate-6bf070d10f671578"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 171 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L171)

<a id="gate-d21bdba2f790d0aa"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L141)

<a id="gate-7bd0440e7d432e46"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 171 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_static_tile_scheduler.hpp#L171)

## sm100_tile_scheduler_group · `PersistentTileSchedulerSm100Group::to_underlying_arguments`

<a id="gate-95440a3ca036d41e"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_group.hpp#L89)

<a id="gate-725d7d26ab27cf22"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 88 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_group.hpp#L88)

<a id="gate-ffe1fa1f4fc3aebf"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_group.hpp#L88)

<a id="gate-8aa6aa564fa4f164"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 88 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_group.hpp#L88)

<a id="gate-1f1dd5c5d3c44168"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 88 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_group.hpp#L88)

<a id="gate-218f0db3c949b12a"></a> `TileShape` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 88 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_group.hpp#L88)

## sm100_tile_scheduler_stream_k · `::AccumulatorPipelineState fixup`

<a id="gate-294457a8791c9d3a"></a> 以下任选一项：（`AccEngine` 必须满足寄存器存储条件）；（`AccEngine` 必须满足Tensor Memory条件）。 [cutlass@e8ecfad7 第 656 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L656)

<a id="gate-1706c1ef4b14763a"></a> 以下任选一项：（`AccEngine` 必须满足寄存器存储条件）；（`AccEngine` 必须满足Tensor Memory条件）。 [hpc-ops@383b07ad 第 650 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L650)

<a id="gate-7324e99fd066681e"></a> 以下任选一项：（`AccEngine` 必须满足寄存器存储条件）；（`AccEngine` 必须满足Tensor Memory条件）。 [cutlass@f3fde583 第 610 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L610)

<a id="gate-a64a4d90c693ba18"></a> 以下任选一项：（`AccEngine` 必须满足寄存器存储条件）；（`AccEngine` 必须满足Tensor Memory条件）。 [cutlass@147f5673 第 650 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L650)

<a id="gate-0688b851d09c6f3e"></a> 以下任选一项：（`AccEngine` 必须满足寄存器存储条件）；（`AccEngine` 必须满足Tensor Memory条件）。 [cutlass@71275920 第 650 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L650)

<a id="gate-991b98ff66fc7aa2"></a> 以下任选一项：（`AccEngine` 必须满足寄存器存储条件）；（`AccEngine` 必须满足Tensor Memory条件）。 [cutlass@df18f5e4 第 618 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L618)

## sm100_tile_scheduler_stream_k · `::AccumulatorPipelineState tmem_fixup`

<a id="gate-89a0729d3ea521c2"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 941 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L941)

<a id="gate-3d065bf4d8128fbf"></a> `AccEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 935 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L935)

<a id="gate-9037353b69bf9630"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 895 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L895)

<a id="gate-798a9eaaf9c66ad0"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 935 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L935)

<a id="gate-3bf65e97ed95c00d"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@71275920 第 935 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L935)

<a id="gate-e2f16c76eed24317"></a> `AccEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 907 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L907)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
