# SM100 gemm · 编译时的形状与类型条件（9）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_gemm_mixed_tma_cpasync_warpspecialized · `GemmUniversal`

<a id="gate-6d39fefc38f9f128"></a> 以下任选一项：（`rank(ProblemShapeGemm{})` 必须等于 `3`）；（`rank(ProblemShapeGemm{})` 必须等于 `4`）。 [cutlass@f3fde583 第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L119)

<a id="gate-74e238d0d06e0d95"></a> 以下任选一项：（`rank(ProblemShapeGemm{})` 必须等于 `3`）；（`rank(ProblemShapeGemm{})` 必须等于 `4`）。 [cutlass@71275920 第 118 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L118)

<a id="gate-365df60cb45b08fe"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L159)

<a id="gate-8babc676fe276604"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L160)

<a id="gate-e608c385dac430d6"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L159)

## sm100_gemm_mixed_tma_cpasync_warpspecialized · `TensorStorage`

<a id="gate-32d29032dd438292"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L259)

<a id="gate-635e0598bb18db06"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 244 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L244)

<a id="gate-c05dd46e37165d54"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 245 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L245)

<a id="gate-34f4477ce0c005f3"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 244 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L244)

## sm100_gemm_tma_warpspecialized · `::operator()`

<a id="gate-93e2d2d5676832dd"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 410 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L410)

<a id="gate-b94e786390255327"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 410 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L410)

<a id="gate-f80f74f893d9f9f1"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 410 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L410)

## sm100_gemm_tma_warpspecialized · `GemmUniversal`

<a id="gate-4a89760beea3ee40"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L103)

<a id="gate-8865191a8e674148"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 103 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L103)

<a id="gate-3c7f94d66bc4a7fa"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L103)

<a id="gate-1e90f6e03d80191d"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 103 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L103)

<a id="gate-84bbcc022f30b6f1"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@df18f5e4 第 103 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L103)

<a id="gate-eb7e33be270d668d"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L83)

<a id="gate-70e10deabcfd0618"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 83 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L83)

<a id="gate-5630d8d811aa7e18"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L83)

<a id="gate-c15fb4ccb3ee62ab"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 83 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L83)

<a id="gate-056bad0497d64a02"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 83 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L83)

## sm100_gemm_tma_warpspecialized · `TensorStorage`

<a id="gate-eda29e28ecf2982a"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L213)

<a id="gate-e93580d2566b8980"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@df18f5e4 第 216 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L216)

## sm100_gemm_tma_warpspecialized_input_transform · `::operator()`

<a id="gate-c6bf09b83fab887b"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L415)

<a id="gate-41299c676622596f"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 415 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L415)

<a id="gate-1e81dc617b0448aa"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 398 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L398)

<a id="gate-34e74c95d620bf9b"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 398 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L398)

## sm100_gemm_tma_warpspecialized_input_transform · `GemmUniversal`

<a id="gate-7612e1e281ee2998"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L101)

<a id="gate-e01cbb401c79f233"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 101 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L101)

<a id="gate-1ca76831b2d9d914"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L101)

<a id="gate-c0758132b77250d6"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@147f5673 第 101 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L101)

<a id="gate-895c5b05aa2723d0"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L101)

<a id="gate-12f590ca3d93dd00"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@df18f5e4 第 101 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L101)

<a id="gate-3953a27c3dbf839f"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 77 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L77)

<a id="gate-5c435a53ad7c5e6c"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 77 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L77)

<a id="gate-ce69d8d005c9c1c5"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 77 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L77)

<a id="gate-0c7f1d8f90bb076e"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@147f5673 第 77 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L77)

<a id="gate-b9b253018fe4a596"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 77 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L77)

<a id="gate-f2e39db5c5f0dcd8"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 77 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L77)

## sm100_gemm_tma_warpspecialized_input_transform · `TensorStorage`

<a id="gate-dafe246e787f34f1"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L208)

<a id="gate-61d8b4fc3e6052f5"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@df18f5e4 第 208 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L208)

## sm100_gemm_tma_warpspecialized_mixed_input_transform · `::operator()`

<a id="gate-8af1af549e5aaad6"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 398 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L398)

<a id="gate-9b855aaa80d3a986"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 398 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L398)

<a id="gate-d7a60a97c974fac9"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 398 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L398)

## sm100_gemm_tma_warpspecialized_mixed_input_transform · `GemmUniversal`

<a id="gate-db78e301f97c8eee"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L98)

<a id="gate-e3ce5766d6c160ce"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 98 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L98)

<a id="gate-d59c20d107616421"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L98)

<a id="gate-5bc153a59fe4d496"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 98 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L98)

<a id="gate-fcb5f485b0c1a934"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L74)

<a id="gate-833ee95940681879"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 74 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L74)

<a id="gate-10c14b17e8bad7b1"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L74)

<a id="gate-4fa3c8fb07b12dfa"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L74)

## sm100_gemm_tma_warpspecialized_mixed_input_transform · `TensorStorage`

<a id="gate-82fbccc071a87e97"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L205)

## sm100_gemm_tma_warpspecialized_mma_transform · `::operator()`

<a id="gate-f14d2ab34adecee0"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 404 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L404)

<a id="gate-9bee5b1ca3e55853"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 404 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L404)

<a id="gate-21c5b79b83d2e713"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@71275920 第 404 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L404)

## sm100_gemm_tma_warpspecialized_mma_transform · `GemmUniversal`

<a id="gate-c01b2a3ad21e3771"></a> `IsOverlappingAccum` 必须为假。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L116)

<a id="gate-3e99d8ba32c489b3"></a> `IsOverlappingAccum` 必须为假。 [hpc-ops@383b07ad 第 116 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L116)

<a id="gate-1bd39fcf5dcdb1b4"></a> `IsOverlappingAccum` 必须为假。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L116)

<a id="gate-c69afe4ff761466d"></a> `IsOverlappingAccum` 必须为假。 [cutlass@71275920 第 116 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L116)

<a id="gate-063aa155726350d0"></a> `IsOverlappingAccum` 必须为假。 [cutlass@df18f5e4 第 116 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L116)

<a id="gate-dece70da15e1a0f7"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L97)

<a id="gate-753d7e3a37869ee2"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 97 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L97)

<a id="gate-d1d9ecef92eed5b6"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L97)

<a id="gate-21069d67ca9163b8"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L97)

<a id="gate-673f929baf12c770"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@df18f5e4 第 97 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L97)

<a id="gate-354bf135f7a20a96"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L80)

<a id="gate-315a334ce05c60f9"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [hpc-ops@383b07ad 第 80 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L80)

<a id="gate-3bf629eb5d3b34bb"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@f3fde583 第 80 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L80)

<a id="gate-d13f99d16cae4b38"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@71275920 第 80 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L80)

<a id="gate-76fb7abcbbc74523"></a> 以下任选一项：（`rank(ProblemShape{})` 必须等于 `3`）；（`rank(ProblemShape{})` 必须等于 `4`）。 [cutlass@df18f5e4 第 80 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L80)

## sm100_gemm_tma_warpspecialized_mma_transform · `TensorStorage`

<a id="gate-5d3f58cd2597be91"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L219)

<a id="gate-a05946415de81786"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@df18f5e4 第 220 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L220)

## sm100_implicit_gemm_tma_warpspecialized · `::operator()`

<a id="gate-08745d267f69159f"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@e8ecfad7 第 415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L415)

<a id="gate-91e205a43149ea2a"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@b46b16d0 第 415 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L415)

## sm100_implicit_gemm_tma_warpspecialized · `ConvUniversal`

<a id="gate-2f697e26427395c6"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L97)

<a id="gate-04aa401c8c13ae28"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [hpc-ops@383b07ad 第 97 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L97)

<a id="gate-2125aec1a2016b26"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L97)

<a id="gate-6efdf78ce56484e4"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@147f5673 第 97 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L97)

<a id="gate-8762ba94bfa73c5a"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@b46b16d0 第 97 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L97)

<a id="gate-fac25c8ad9339ab4"></a> `ArchTag::kMinComputeCapability` 最小为 `100`。 [cutlass@df18f5e4 第 99 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L99)

## sm100_implicit_gemm_tma_warpspecialized · `TensorStorage`

<a id="gate-37069d5128bd36e4"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [hpc-ops@383b07ad 第 191 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L191)

<a id="gate-2e55903f02c3187b"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L191)

<a id="gate-aff9c6a71cecfcfd"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@147f5673 第 191 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L191)

<a id="gate-1c4ab2921810c05e"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@df18f5e4 第 200 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L200)

## sm100_mixed_dtype_blockwise_layout · `Sm100MixedInputBlockwiseScaleConfig::smem_atom_layout_scale`

<a id="gate-387bb9ae258fe2ee"></a> `CtaShape_MN_K` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L69)

## sm100_pipeline · `::consumer_release_2x1SM`

<a id="gate-e236f22cc90288d8"></a> `is_2sm_mma` 必须为真。 [cutlass@f3fde583 第 276 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L276)

<a id="gate-922210e8e7f71632"></a> `is_2sm_mma` 必须为真。 [cutlass@df18f5e4 第 274 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L274)

## sm100_pipeline · `::init_barriers`

<a id="gate-fdb7efe0209d4649"></a> 当 `条件分支 (warp_idx == params.initializing_warp)` 生效时，以下任选一项：（`IsDynamicCluster` 必须为真）；（同时满足：（`cluster_shape 的 mode 0 长度 % atom_thr_shape 的 mode 0 长度` 必须等于 `0`）；（`cluster_shape 的 mode 1 长度 % atom_thr_shape 的 mode 1 长度` 必须等于 `0`））。 [cutlass@f3fde583 第 355 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L355)

## sm100_pipeline · `::producer_commit_2x1SM`

<a id="gate-1c7206024c37a670"></a> `is_2sm_mma` 必须为真。 [cutlass@f3fde583 第 884 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L884)

<a id="gate-665c19da631bb453"></a> `is_2sm_mma` 必须为真。 [cutlass@df18f5e4 第 821 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L821)

## sm100_pipeline · `PipelineTmaSparseUmmaAsync::producer_try_acquire`

<a id="gate-cc3f4cbd7ddf9b23"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 1229 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L1229)

<a id="gate-ec6d7b2fa0d56460"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 1234 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L1234)

## sm100_pipeline · `PipelineTmaTransformAsync`

<a id="gate-2fd8e46e74ad7954"></a> 当 `条件分支 (warp_idx == params.initializing_warp)` 生效时，以下任选一项：（`IsDynamicCluster` 必须为真）；（同时满足：（`cluster_shape 的 mode 0 长度 % atom_thr_shape 的 mode 0 长度` 必须等于 `0`）；（`cluster_shape 的 mode 1 长度 % atom_thr_shape 的 mode 1 长度` 必须等于 `0`））。 [cutlass@df18f5e4 第 335 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L335)

<a id="gate-bd9fab7844cf2610"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 314 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L314)

<a id="gate-8bfc795dedfc49b5"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 332 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L332)

<a id="gate-e1218aaccc07a1ff"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 312 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L312)

<a id="gate-a44e8b276be686c5"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 319 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L319)

<a id="gate-e390622a358fc65e"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 337 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L337)

<a id="gate-aab253ea11472422"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 317 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L317)

## sm100_pipeline · `PipelineTmaUmmaAsync`

<a id="gate-23df9ba87250a596"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 629 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L629)

<a id="gate-7415ec1c6e6b865f"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 647 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L647)

<a id="gate-d319f795aa64d655"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 566 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L566)

<a id="gate-992142062ef78adc"></a> 以下任选一项：（`InitBarriers`、`cute::true_type` 必须满足“类型相同”）；（`InitBarriers`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 589 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L589)

<a id="gate-355f9f5729951b17"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 634 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L634)

<a id="gate-d2e221cdde538f18"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 652 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L652)

<a id="gate-df0af91cd22932e7"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 571 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L571)

<a id="gate-34b2146bd13433d5"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 594 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L594)

## sm100_pipeline · `PipelineUmmaAsync::producer_try_acquire`

<a id="gate-ede02b6d83ca3340"></a> 以下任选一项：（`InitMasks`、`cute::true_type` 必须满足“类型相同”）；（`InitMasks`、`cute::false_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L174)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
