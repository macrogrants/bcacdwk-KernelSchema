# SM103 gemm · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm103_blockscaled_gemm_array_tma_warpspecialized · `::operator()`

<a id="gate-3459ddb740cc78b5"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 518 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L518)

<a id="gate-e0fd6b67900e3a0c"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 518 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L518)

<a id="gate-2e02c3ef9cb28abc"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 510 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L510)

<a id="gate-3d1e0f7a51167982"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 510 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L510)

## sm103_blockscaled_gemm_array_tma_warpspecialized · `GemmUniversal`

<a id="gate-d8d857fa44df50e0"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L102)

<a id="gate-4c018755f7d776d5"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 102 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L102)

<a id="gate-8c6648bd369e7400"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L102)

<a id="gate-a1409efcead5706b"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@147f5673 第 102 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L102)

<a id="gate-e9c437008de2df5b"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 102 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L102)

<a id="gate-9ab3367b3edd886c"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L80)

<a id="gate-64bbb1545b71e622"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 80 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L80)

<a id="gate-d856c1d9f341eec9"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L80)

<a id="gate-f70f1ff36c0e28af"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@147f5673 第 80 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L80)

<a id="gate-4b1806aac230fdfb"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L80)

## sm103_blockscaled_gemm_array_tma_warpspecialized · `TensorStorage`

<a id="gate-cd7998aca724f49c"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L236)

## sm103_blockscaled_gemm_tma_warpspecialized · `::operator()`

<a id="gate-5ec964db7964e2c2"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 435 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L435)

<a id="gate-0c634ff8abd56aa8"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 435 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L435)

<a id="gate-53e96df83e7ed038"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 427 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L427)

<a id="gate-8b84ba7c76edff78"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 427 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L427)

## sm103_blockscaled_gemm_tma_warpspecialized · `GemmUniversal`

<a id="gate-cb4af1c82f477911"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-a6483cfc1c9ff724"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 100 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-035d3fb4cd3a35c6"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-e930b6eb2ec3e112"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@147f5673 第 100 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-a5526292cb900c3e"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L100)

<a id="gate-edb061fbeedc1282"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L80)

<a id="gate-71f927690ee94d6b"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 80 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L80)

<a id="gate-cd736577046b4d20"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L80)

<a id="gate-1b6ed9088a48a362"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@147f5673 第 80 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L80)

<a id="gate-a6423ecd719e0aec"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L80)

## sm103_blockscaled_gemm_tma_warpspecialized · `TensorStorage`

<a id="gate-1ea7338b62d9673a"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L215)

[返回SM103 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-7b6b79958)
