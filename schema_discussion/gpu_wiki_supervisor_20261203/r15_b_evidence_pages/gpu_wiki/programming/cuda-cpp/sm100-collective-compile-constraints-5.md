# SM100 collective · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_blockscaled_sparse_mma_warpspecialized · `CollectiveMma`

<a id="gate-c8f8fb5fb9f441e6"></a> `shape<2>(CtaShape_MNK{}) % SfAtomK{}` 必须等于 `0`。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L147)

<a id="gate-f44526a97da1b989"></a> `shape<2>(CtaShape_MNK{}) % SfAtomK{}` 必须等于 `0`。 [hpc-ops@383b07ad 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L144)

<a id="gate-1c3b515296a2d89f"></a> `shape<2>(CtaShape_MNK{}) % SfAtomK{}` 必须等于 `0`。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L144)

<a id="gate-d886175d474fd7ba"></a> `shape<2>(CtaShape_MNK{}) % SfAtomK{}` 必须等于 `0`。 [cutlass@147f5673 第 144 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L144)

## sm100_blockscaled_sparse_mma_warpspecialized · `LoadParams::MmaParams::mma`

<a id="gate-c3178d5817b38316"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1167)

<a id="gate-b7d15867addb117c"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1164 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1164)

<a id="gate-1adfaefa1e6f466a"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1164)

<a id="gate-c9d80288db8a6142"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1164 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1164)

<a id="gate-ad15799b15c1d305"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1168)

<a id="gate-c7a173adc4564b22"></a> `rank(FrgLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 1165 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1165)

<a id="gate-684e7681cbbecec6"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 1165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1165)

<a id="gate-3eb0ac2e47bf466f"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@147f5673 第 1165 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1165)

## sm100_blockscaled_sparse_mma_warpspecialized · `LoadParams::MmaParams::mma_init`

<a id="gate-619d82ab373a112a"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 1011 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1011)

<a id="gate-db2bd5e0355e259c"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 1008 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1008)

<a id="gate-ec4e4433634628d0"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 1008 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1008)

<a id="gate-bd1861be44eddcbc"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@147f5673 第 1008 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1008)

<a id="gate-553757abcc4344d4"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 1012 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1012)

<a id="gate-2dc11689285adfab"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 1009 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1009)

<a id="gate-cdda9b22daf32c34"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 1009 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1009)

<a id="gate-04e4fe542ef6f166"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@147f5673 第 1009 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1009)

<a id="gate-31880a0f6014088a"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sE 的 mode 3 长度`。 [cutlass@e8ecfad7 第 1013 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1013)

<a id="gate-02e7a3bc383506ef"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sE 的 mode 3 长度`。 [hpc-ops@383b07ad 第 1010 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1010)

<a id="gate-bd2b9bf39aedd0e7"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sE 的 mode 3 长度`。 [cutlass@f3fde583 第 1010 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1010)

<a id="gate-5716e3e5b94aef36"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sE 的 mode 3 长度`。 [cutlass@147f5673 第 1010 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1010)

## sm100_blockscaled_sparse_umma_builder · `CollectiveBuilder`

<a id="gate-afc3172110b129e6"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L176)

<a id="gate-cad31d276d07cee5"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 176 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L176)

<a id="gate-bafc27a7714364be"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 171 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L171)

<a id="gate-2d33875a9110d2f5"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 176 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L176)

## sm100_blockscaled_umma_builder · `::check_input_datatypes`

<a id="gate-7c2f0f4d3e9efb0d"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 256 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L256)

<a id="gate-9e6bcd5adaaff26f"></a> 同时满足：（`SfVectorSizeA` 必须等于 `32`）；（`SfVectorSizeB` 必须等于 `32`）。 [cutlass@df18f5e4 第 237 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L237)

<a id="gate-b0caaa3b9f0ac09b"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，同时满足：（`SfVectorSizeA` 必须等于 `32`）；（`SfVectorSizeB` 必须等于 `32`）。 [cutlass@df18f5e4 第 284 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L284)

<a id="gate-52ee2810497656d7"></a> `SfVectorSizeA` 必须等于 `SfVectorSizeB`。 [cutlass@df18f5e4 第 187 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L187)

<a id="gate-2d29cb135c4e7775"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@df18f5e4 第 290 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L290)

<a id="gate-e1ac5095e88ba1da"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支，前项的 else 分支，条件分支 (SfVectorSizeA == 16 &#124;&#124; SfVectorSizeB == 16 &#124;&#124; cute::is_same_v<ElementSFA, cutlass::float_ue4m3_t> )` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@df18f5e4 第 301 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L301)

<a id="gate-95490a32b932d379"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [cutlass@df18f5e4 第 282 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L282)

<a id="gate-625a6f8c864c5bc8"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [cutlass@df18f5e4 第 186 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L186)

<a id="gate-303ea8a93c45972a"></a> `ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 203 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L203)

<a id="gate-5d91162522e67f14"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 281 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L281)

<a id="gate-ba43d09f3fa1b130"></a> 以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 192 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L192)

<a id="gate-95f0c9e65817800f"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 252 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L252)

<a id="gate-a0f5c7bbad8db44f"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，`detail::find_vector_size<KernelScheduleType>()` 必须等于 `SfVectorSizeA`。 [cutlass@df18f5e4 第 291 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L291)

## sm100_blockscaled_umma_builder · `::is_2sm`

<a id="gate-3288662e70444138"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, KernelScheduleType>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)` 生效时，`get<0>(TileShape_MNK{})` 必须不同于 `256`。 [cutlass@df18f5e4 第 330 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L330)

<a id="gate-40a963b3da164707"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, KernelScheduleType>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)，前项的 else 分支，条件分支 (cute::is_static_v<ClusterShape_MNK> && cute::get<0>(ClusterShape_MNK{}) % 2 == 0)，条件分支 (get<0>(TileShape_MNK{}) == 256)，前项的 else 分支，条件分支 (get<0>(TileShape_MNK{}) == 128)，前项的 else 分支` 生效时，`get<0>(TileShape_MNK{})` 必须等于 `0`。 [cutlass@df18f5e4 第 342 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L342)

## sm100_blockscaled_umma_builder · `::select_instr`

<a id="gate-17200947cf022a6c"></a> 当 `前项的 else 分支，前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> >= 6 && sizeof_bits_v<ElementA> <= 8) && (sizeof_bits_v<ElementB> >= 6 && sizeof_bits_v<ElementB> <= 8))` 生效时，`SFVectorSize` 必须等于 `32`。 [cutlass@df18f5e4 第 384 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L384)

<a id="gate-67536330f0119d1f"></a> 当 `前项的 else 分支，前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> >= 6 && sizeof_bits_v<ElementA> <= 8) && (sizeof_bits_v<ElementB> >= 6 && sizeof_bits_v<ElementB> <= 8))，前项的 else 分支，前项的 else 分支，条件分支 (sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4)，条件分支 (UmmaMajorA == UMMA::Major::K && UmmaMajorB == UMMA::Major::K)，前项的 else 分支` 生效时，`SFVectorSize` 必须等于 `32`。 [cutlass@df18f5e4 第 399 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L399)

## sm100_blockscaled_umma_builder · `::sm100_cluster_shape_to_tma_atom_SFB`

<a id="gate-05cacb573397a86e"></a> `cluster_shape_mnk 的秩` 必须等于 `3`。 [cutlass@df18f5e4 第 96 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L96)

<a id="gate-d12a9e9113baa0c2"></a> 当 `条件分支 (cute::size(atom_thr_id) == 2)，前项的 else 分支，条件分支 (size(atom_thr_id) == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 105 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L105)

## sm100_blockscaled_umma_builder · `::sm100_make_blockscaled_1sm_trivial_tiled_mma`

<a id="gate-c03dd957e0213cc3"></a> `M` 必须等于 `128`。 [cutlass@df18f5e4 第 428 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L428)

<a id="gate-8b9c926ed1a5c6d9"></a> 以下任选一项：（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@df18f5e4 第 432 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L432)

<a id="gate-7aa916a0efac45d0"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 457 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L457)

## sm100_blockscaled_umma_builder · `::sm100_make_blockscaled_2sm_trivial_tiled_mma`

<a id="gate-e405f1e5580b20c2"></a> `M` 必须等于 `256`。 [cutlass@df18f5e4 第 477 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L477)

<a id="gate-0264d597f716e958"></a> 以下任选一项：（`N` 必须等于 `128`）；（`N` 必须等于 `192`）；（`N` 必须等于 `256`）。 [cutlass@df18f5e4 第 481 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L481)

<a id="gate-f0d41fe7fd39edf1"></a> 当 `条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4F6F8)，前项的 else 分支，条件分支 (Instr == detail::blockscaled::BlockScaledInstr::MXF4_NVF4)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 504 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L504)

## sm100_blockscaled_umma_builder · `CollectiveBuilder`

<a id="gate-6c400c2cbab666b0"></a> `PipelineStages` 必须大于 `0`。 [cutlass@e8ecfad7 第 265 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L265)

<a id="gate-cc747a57dd82a157"></a> `PipelineStages` 必须大于 `0`。 [hpc-ops@383b07ad 第 265 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L265)

<a id="gate-931091d6108dbe13"></a> `PipelineStages` 必须大于 `0`。 [cutlass@f3fde583 第 259 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L259)

<a id="gate-965842dc4ed2e21e"></a> `PipelineStages` 必须大于 `0`。 [cutlass@147f5673 第 265 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L265)

<a id="gate-cf5c897b504c9a07"></a> `PipelineStages` 必须大于 `0`。 [cutlass@71275920 第 265 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L265)

<a id="gate-d8ee61b4e41cab19"></a> `PipelineStages` 必须大于 `0`。 [cutlass@b46b16d0 第 264 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L264)

<a id="gate-0a6fc1c873b71d2b"></a> `PipelineStages` 必须大于 `0`。 [cutlass@df18f5e4 第 741 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L741)

<a id="gate-188532bbc960fb64"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L147)

<a id="gate-f0515083b2f57e0e"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 146 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L146)

<a id="gate-6d96a26622030d2d"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 143 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L143)

<a id="gate-92e44f317bcfc33f"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 146 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L146)

<a id="gate-00baafc467f92993"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 146 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L146)

<a id="gate-6253a10ce80c6bae"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@b46b16d0 第 146 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L146)

<a id="gate-f5f640a11f95dde8"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 627 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L627)

## sm100_blockwise_umma_builder · `CollectiveBuilder`

<a id="gate-a36dd8ef847ee483"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@e8ecfad7 第 358 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L358)

<a id="gate-445c4b75b2a651ce"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [hpc-ops@383b07ad 第 358 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L358)

<a id="gate-7167a3d7d547d19b"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@f3fde583 第 353 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L353)

<a id="gate-bedb35d1a313e466"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@147f5673 第 356 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L356)

<a id="gate-c8120babd70876bd"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@71275920 第 356 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L356)

<a id="gate-c6733d419327a92d"></a> `AccumulatorPipelineStageCount` 必须大于 `0`。 [cutlass@df18f5e4 第 232 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L232)

<a id="gate-04485d0181446ea9"></a> `BlockTileA_K{}` 必须等于 `BlockTileB_K{}`。 [cutlass@e8ecfad7 第 337 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L337)

<a id="gate-978dc568ffea3ee8"></a> `BlockTileA_K{}` 必须等于 `BlockTileB_K{}`。 [hpc-ops@383b07ad 第 337 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L337)

<a id="gate-ed47ccdbe0016a59"></a> `BlockTileA_K{}` 必须等于 `BlockTileB_K{}`。 [cutlass@f3fde583 第 332 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L332)

<a id="gate-0dc474cf24d28aff"></a> `BlockTileA_K{}` 必须等于 `BlockTileB_K{}`。 [cutlass@147f5673 第 335 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L335)

<a id="gate-288147baa5913d4f"></a> `BlockTileA_K{}` 必须等于 `BlockTileB_K{}`。 [cutlass@71275920 第 335 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L335)

<a id="gate-f935969b1d0fc114"></a> `BlockTileA_K{}` 必须等于 `BlockTileB_K{}`。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L211)

<a id="gate-e0fd9a8a653abd0e"></a> `PipelineStages` 必须大于 `0`。 [cutlass@e8ecfad7 第 411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L411)

<a id="gate-d16ed65e111b2a1a"></a> `PipelineStages` 必须大于 `0`。 [hpc-ops@383b07ad 第 412 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L412)

<a id="gate-e4ab4e2821c5785c"></a> `PipelineStages` 必须大于 `0`。 [cutlass@f3fde583 第 405 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L405)

<a id="gate-df85173883d02a6d"></a> `PipelineStages` 必须大于 `0`。 [cutlass@147f5673 第 410 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L410)

<a id="gate-8af540b567a6a65a"></a> `PipelineStages` 必须大于 `0`。 [cutlass@71275920 第 410 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L410)

<a id="gate-f0373e4093317386"></a> `PipelineStages` 必须大于 `0`。 [cutlass@df18f5e4 第 274 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L274)

<a id="gate-840f8aeea034bbba"></a> 同时满足：（`depth(GmemLayoutSFATag{})` 必须等于 `2`）；（`depth(GmemLayoutSFBTag{})` 必须等于 `2`）。 [cutlass@df18f5e4 第 164 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L164)

<a id="gate-0aefded04ea368fe"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@e8ecfad7 第 288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L288)

<a id="gate-87f96db7f5f6f4d8"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [hpc-ops@383b07ad 第 288 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L288)

<a id="gate-9b1301d9286c9bd7"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@f3fde583 第 283 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L283)

<a id="gate-0c0a48a965a8398f"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@147f5673 第 286 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L286)

<a id="gate-af480028cdb15b27"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@71275920 第 286 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L286)

<a id="gate-54df2c6cb87752d5"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 280 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L280)

<a id="gate-26dcb8d2551b82eb"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 280 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L280)

<a id="gate-fa7fdc8ac6ca438d"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 275 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L275)

<a id="gate-00fa9256253d6da2"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 278 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L278)

<a id="gate-e65d1e2bc159ee54"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 278 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L278)

<a id="gate-291edf25dada8f89"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L156)

<a id="gate-9b8a6e76a1d7e15c"></a> `size<0>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@e8ecfad7 第 388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L388)

<a id="gate-580f89343c09916a"></a> `size<0>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityM`。 [hpc-ops@383b07ad 第 389 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L389)

<a id="gate-3bd2061cd962af50"></a> `size<0>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@f3fde583 第 382 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L382)

<a id="gate-9603ce9a1d4d8ab4"></a> `size<0>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@147f5673 第 387 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L387)

<a id="gate-5f94624a0df0bcd6"></a> `size<0>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@71275920 第 387 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L387)

<a id="gate-5678e4d932b7b8e8"></a> `size<0>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@df18f5e4 第 260 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L260)

<a id="gate-b4abcf9f3aca8348"></a> `size<1,0>(GmemLayoutSFATag{})` 必须等于 `size<1, 0>(GmemLayoutSFBTag{})`。 [cutlass@df18f5e4 第 166 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L166)

<a id="gate-52cf6693a5181bd3"></a> `size<1,0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1,0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@e8ecfad7 第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L291)

<a id="gate-ae3f328cb7796574"></a> `size<1,0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1,0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [hpc-ops@383b07ad 第 291 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L291)

<a id="gate-2b854bfd62b1740c"></a> `size<1,0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1,0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@f3fde583 第 286 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L286)

<a id="gate-1ceab2db714fb611"></a> `size<1,0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1,0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@147f5673 第 289 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L289)

<a id="gate-a09efe7181dfb72e"></a> `size<1,0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1,0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@71275920 第 289 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L289)

<a id="gate-828e1c0cb986b2de"></a> `size<1>(CtaTileShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@e8ecfad7 第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L389)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
