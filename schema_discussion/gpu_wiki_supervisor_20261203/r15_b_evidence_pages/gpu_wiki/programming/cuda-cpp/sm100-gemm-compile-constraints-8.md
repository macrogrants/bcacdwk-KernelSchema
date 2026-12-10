# SM100 gemm · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized`

<a id="gate-8d66c968c82dab47"></a> `TileShapeL{} % TileShapeR{}` 必须等于 `0`。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L90)

<a id="gate-f4ccc7072c2c89fe"></a> `kBytesLoadKC` 必须等于 `kBytesLoadVC`。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L194)

<a id="gate-e009d10a1c6e0f0a"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L223)

<a id="gate-5fd86d89167fe604"></a> `TransposeTensorStride`、`typename CollectiveMmaPV::StrideB` 必须满足“类型相同”。 [cutlass@f3fde583 第 147 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L147)

<a id="gate-87d092648b43ee59"></a> `typename CollectiveMmaQK::AtomThrShapeMNK{}` 必须等于 `typename CollectiveMmaPV::AtomThrShapeMNK{}`。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L152)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue`

<a id="gate-7094787dfaa424f2"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 1833 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1833)

<a id="gate-ff85ff5ce06e7772"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 1834 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1834)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized::epilogue_reduction`

<a id="gate-582d62a18615a131"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 2020 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2020)

<a id="gate-cf14ff14df66cb97"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 2021 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2021)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized::rescale`

<a id="gate-63eb6ddf1d3306bb"></a> `shape<1>(tOtO)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 1777 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1777)

<a id="gate-6df871f03588c4de"></a> `shape<2>(tOtO)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 1778 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1778)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized::softmax`

<a id="gate-39728e75302a0eaf"></a> `ElementAcc`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 1738 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1738)

<a id="gate-8f4a9ca2dcd2338c"></a> `shape<1>(tStS)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 1659 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1659)

<a id="gate-d26be49d506fc8f5"></a> `shape<2>(tStS)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 1660 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1660)

<a id="gate-26f1ea62184f886c"></a> `size(tTR_rAcc_float2) % size(sums)` 必须等于 `0`。 [cutlass@f3fde583 第 1741 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1741)

## sm100_gemm_array_tma_warpspecialized · `::operator()`

<a id="gate-e75bb8bfd5280ebe"></a> 当 `条件分支 (is_participant.main_load)，前项的 else 分支，条件分支 (is_participant.sched)，条件分支 (IsSchedDynamicPersistent)，前项的 else 分支` 生效时，以下任选一项：（`IsTensorMapUpdateAsync` 必须为真）；（`IsSchedDynamicPersistent` 必须为真）。 [cutlass@e8ecfad7 第 1082 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L1082)

<a id="gate-37f5bce74d925b11"></a> 当 `条件分支 (is_participant.main_load)，前项的 else 分支，条件分支 (is_participant.sched)，条件分支 (IsSchedDynamicPersistent)，前项的 else 分支` 生效时，以下任选一项：（`IsTensorMapUpdateAsync` 必须为真）；（`IsSchedDynamicPersistent` 必须为真）。 [hpc-ops@383b07ad 第 1082 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L1082)

<a id="gate-8f30b645b5df062e"></a> 当 `条件分支 (is_participant.main_load)，前项的 else 分支，条件分支 (is_participant.sched)，条件分支 (IsSchedDynamicPersistent)，前项的 else 分支` 生效时，以下任选一项：（`IsTensorMapUpdateAsync` 必须为真）；（`IsSchedDynamicPersistent` 必须为真）。 [cutlass@147f5673 第 1082 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L1082)

<a id="gate-9f46306c50d7ff45"></a> 当 `条件分支 (is_participant.main_load)，前项的 else 分支，条件分支 (is_participant.sched)，条件分支 (IsSchedDynamicPersistent)，前项的 else 分支` 生效时，以下任选一项：（`IsTensorMapUpdateAsync` 必须为真）；（`IsSchedDynamicPersistent` 必须为真）。 [cutlass@71275920 第 1082 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L1082)

<a id="gate-16052b40ebf3ee24"></a> 当 `条件分支 (is_participant.main_load)，前项的 else 分支，条件分支 (is_participant.sched)，条件分支 (IsSchedDynamicPersistent)，前项的 else 分支` 生效时，以下任选一项：（`IsTensorMapUpdateAsync` 必须为真）；（`IsSchedDynamicPersistent` 必须为真）。 [cutlass@b46b16d0 第 1082 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L1082)

<a id="gate-ad2bf689e1a5501f"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 553 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L553)

<a id="gate-924e3afc76ab05d0"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 553 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L553)

<a id="gate-373fea996c2ff4d6"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 553 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L553)

<a id="gate-f086b167c29753f5"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 553 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L553)

<a id="gate-3da08bfaad7d0b6d"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@b46b16d0 第 553 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L553)

## sm100_gemm_array_tma_warpspecialized · `GemmUniversal`

<a id="gate-6b3e0b3937f0f352"></a> 以下任选一项：（`IsTensorMapUpdateAsync` 必须为假）；（`CollectiveEpilogue::NumMaxSchedulerPipelineStageCount` 最小为 `SchedulerPipelineStageCount`）。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L165)

<a id="gate-4f14cb0932842e73"></a> 以下任选一项：（`IsTensorMapUpdateAsync` 必须为假）；（`CollectiveEpilogue::NumMaxSchedulerPipelineStageCount` 最小为 `SchedulerPipelineStageCount`）。 [hpc-ops@383b07ad 第 165 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L165)

<a id="gate-47f26143e71c0c0c"></a> 以下任选一项：（`IsTensorMapUpdateAsync` 必须为假）；（`CollectiveEpilogue::NumMaxSchedulerPipelineStageCount` 最小为 `SchedulerPipelineStageCount`）。 [cutlass@147f5673 第 165 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L165)

<a id="gate-1b76e41b12801b31"></a> 以下任选一项：（`IsTensorMapUpdateAsync` 必须为假）；（`CollectiveEpilogue::NumMaxSchedulerPipelineStageCount` 最小为 `SchedulerPipelineStageCount`）。 [cutlass@71275920 第 165 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L165)

<a id="gate-b307796fc46d3b49"></a> 以下任选一项：（`IsTensorMapUpdateAsync` 必须为假）；（`CollectiveEpilogue::NumMaxSchedulerPipelineStageCount` 最小为 `SchedulerPipelineStageCount`）。 [cutlass@b46b16d0 第 165 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L165)

<a id="gate-f9edc3b06420f032"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L109)

<a id="gate-126403ba242ebdc7"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 109 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L109)

<a id="gate-31663cf2aeaa7149"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L109)

<a id="gate-0d0dd85239123fbd"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@147f5673 第 109 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L109)

<a id="gate-08d3207fc0efbe98"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 109 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L109)

<a id="gate-8a1348d39fcf6bb1"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@b46b16d0 第 109 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L109)

<a id="gate-f97bfc46ae7f4d07"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@df18f5e4 第 110 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L110)

<a id="gate-dde83bca84062dc6"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L86)

<a id="gate-f14be7490272b60d"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 86 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L86)

<a id="gate-7810a76f8fcd29e9"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L86)

<a id="gate-c221cc0cf655b38f"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@147f5673 第 86 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L86)

<a id="gate-c75f6d9032a719b1"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 86 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L86)

<a id="gate-62fcaedc48a7f5f7"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@b46b16d0 第 86 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L86)

<a id="gate-0b75a0aaf24886d3"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 87 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L87)

## sm100_gemm_array_tma_warpspecialized · `TensorStorage`

<a id="gate-15a4ab3473a61d91"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 229 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L229)

<a id="gate-53424b8bbbd44d40"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@df18f5e4 第 228 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L228)

## sm100_gemm_array_tma_warpspecialized_input_transform · `::operator()`

<a id="gate-46a954853bd56c28"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 439 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L439)

<a id="gate-f557720e37b1e769"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 439 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L439)

<a id="gate-f0d8d52f1ad45905"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 422 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L422)

<a id="gate-0cd913e36c0f280f"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 422 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L422)

## sm100_gemm_array_tma_warpspecialized_input_transform · `GemmUniversal`

<a id="gate-0496db1917f3cc31"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L103)

<a id="gate-0b4471c1238d849e"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 103 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L103)

<a id="gate-398462df943cbe35"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L103)

<a id="gate-f6ea501b241b876c"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@147f5673 第 103 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L103)

<a id="gate-64ba84e1299e9f8b"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 103 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L103)

<a id="gate-3f548e95cc652859"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@df18f5e4 第 103 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L103)

<a id="gate-204d8ef52aa95490"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L78)

<a id="gate-a197c96e144e1c4e"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [hpc-ops@383b07ad 第 78 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L78)

<a id="gate-0cd09a574890ea2d"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L78)

<a id="gate-3ee1363b6d0a85e9"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [cutlass@147f5673 第 78 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L78)

<a id="gate-f618f63b3ea9d9dc"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [cutlass@71275920 第 78 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L78)

<a id="gate-02d5690cba776b3f"></a> `rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`。 [cutlass@df18f5e4 第 78 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L78)

## sm100_gemm_array_tma_warpspecialized_input_transform · `TensorStorage`

<a id="gate-cca446d91b516dfc"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 225 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L225)

<a id="gate-30329ab0619439ca"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@df18f5e4 第 219 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L219)

## sm100_gemm_array_tma_warpspecialized_mma_transform · `::operator()`

<a id="gate-3aaa08850b1b8f8b"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L495)

<a id="gate-19eb39b5be9dd400"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 495 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L495)

<a id="gate-f7c4d472b60b308f"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 495 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L495)

<a id="gate-67825e21e0a852af"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 495 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L495)

## sm100_gemm_array_tma_warpspecialized_mma_transform · `GemmUniversal`

<a id="gate-ea5a882e61369d22"></a> `IsOverlappingAccum` 必须为假。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L127)

<a id="gate-2ef85ad5613febe6"></a> `IsOverlappingAccum` 必须为假。 [hpc-ops@383b07ad 第 127 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L127)

<a id="gate-6ae06222a5608fe5"></a> `IsOverlappingAccum` 必须为假。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L127)

<a id="gate-71a108bea1b47a76"></a> `IsOverlappingAccum` 必须为假。 [cutlass@147f5673 第 127 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L127)

<a id="gate-767412cd3bb6a8d3"></a> `IsOverlappingAccum` 必须为假。 [cutlass@71275920 第 127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L127)

<a id="gate-fb70955e7faca21d"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L106)

<a id="gate-b69c020026343f62"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 106 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L106)

<a id="gate-1aa0eefbb86d2ad8"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L106)

<a id="gate-b6f557a0a0e95b11"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@147f5673 第 106 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L106)

<a id="gate-0631f938af660795"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L106)

<a id="gate-938dade0ce736738"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L83)

<a id="gate-a769d9c17ae93f51"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 83 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L83)

<a id="gate-26a76cea412a6715"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L83)

<a id="gate-ddf54ee5774c126b"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@147f5673 第 83 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L83)

<a id="gate-2b0604ed7c29ce64"></a> 以下任选一项：（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `3`）；（`rank(typename ProblemShape::UnderlyingProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 83 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L83)

## sm100_gemm_array_tma_warpspecialized_mma_transform · `TensorStorage`

<a id="gate-03aa1496e02c13d3"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 237 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L237)

## sm100_gemm_cpasync_warpspecialized · `::operator()`

<a id="gate-e6ae94e274581f31"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 375 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L375)

<a id="gate-69b5dd766f74583f"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 374 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L374)

<a id="gate-41f2f8fcbcc2194a"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 374 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L374)

## sm100_gemm_cpasync_warpspecialized · `GemmUniversal`

<a id="gate-69bb00f7a997cf36"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L92)

<a id="gate-89f51329f3de3620"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 92 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L92)

<a id="gate-848e134625867998"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L92)

<a id="gate-443633be53370fc4"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 92 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L92)

<a id="gate-46da65e24c9be919"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L75)

<a id="gate-25bf766fcc1808f3"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 75 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L75)

<a id="gate-514520451cc36fe3"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L75)

<a id="gate-072b805fd8281663"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 75 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L75)

<a id="gate-f592a32532fac222"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@e8ecfad7 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L113)

<a id="gate-0e1777dfabddac38"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 113 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L113)

<a id="gate-6e79c8f614fa14ef"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@f3fde583 第 113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L113)

<a id="gate-11fee7d585b26610"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@71275920 第 113 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L113)

## sm100_gemm_cpasync_warpspecialized · `TensorStorage`

<a id="gate-d22994bd506bd731"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L191)

## sm100_gemm_mixed_tma_cpasync_warpspecialized · `GemmUniversal`

<a id="gate-87a85ddc6712a1e3"></a> `IsOverlappingAccum` 必须为假。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="gate-806a287d6b57379d"></a> `IsOverlappingAccum` 必须为假。 [hpc-ops@383b07ad 第 152 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L152)

<a id="gate-4ee4b44e7b6d7267"></a> `IsOverlappingAccum` 必须为假。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L153)

<a id="gate-73e70cfe2dd3d2f3"></a> `IsOverlappingAccum` 必须为假。 [cutlass@71275920 第 152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L152)

<a id="gate-e865f2643d89e6f1"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L149)

<a id="gate-237240f40dedbd45"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L135)

<a id="gate-f2b2863de4de1255"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L136)

<a id="gate-cda9ceaf9f92e989"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 135 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L135)

<a id="gate-f82fcfabc1042a67"></a> 以下任选一项：（`rank(ProblemShapeGemm{})` 必须等于 `3`）；（`rank(ProblemShapeGemm{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L132)

<a id="gate-3c1fcd12b2d8f15a"></a> 以下任选一项：（`rank(ProblemShapeGemm{})` 必须等于 `3`）；（`rank(ProblemShapeGemm{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 118 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L118)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
