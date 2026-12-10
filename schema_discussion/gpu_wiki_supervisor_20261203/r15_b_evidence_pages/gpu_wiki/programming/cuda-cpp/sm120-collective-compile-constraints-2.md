# SM120 collective · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm120_blockscaled_mma_array_tma · `CollectiveMma`

<a id="gate-9fa926e92a93458e"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 102 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L102)

<a id="gate-d2aec469351d0839"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L102)

<a id="gate-3788cef853d6276c"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@147f5673 第 102 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L102)

<a id="gate-75955e9d38ce05fd"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L184)

<a id="gate-88fc9fa298ae9f51"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 184 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L184)

<a id="gate-47c537fc5b609e0d"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@f3fde583 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L184)

<a id="gate-a7a2c4b365046637"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@147f5673 第 184 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L184)

<a id="gate-d7f0dd462d123f12"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L186)

<a id="gate-6af805275f56e76e"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [hpc-ops@383b07ad 第 186 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L186)

<a id="gate-e7dd32c4a082ee72"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@f3fde583 第 186 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L186)

<a id="gate-b2055ec0846dbcb5"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@147f5673 第 186 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L186)

<a id="gate-80c426e4a25bcb72"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L176)

<a id="gate-a404e84a543b616c"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 176 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L176)

<a id="gate-693eebff156c3738"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L176)

<a id="gate-97c3dae8eb6b3bfb"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@147f5673 第 176 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L176)

<a id="gate-e99c5273e6b5c4f5"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L180)

<a id="gate-230902c3f2c7e1b6"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 180 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L180)

<a id="gate-dcbb6b7a5f5ec8be"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 180 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L180)

<a id="gate-2dd697605b29b646"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@147f5673 第 180 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L180)

<a id="gate-11afc0a41f9711b9"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L222)

<a id="gate-1d15892a7e66fcf3"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 211 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L211)

<a id="gate-c5e7ca494f3e5aee"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L211)

<a id="gate-6357944068728c1f"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@147f5673 第 211 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L211)

<a id="gate-072b1be997be73d1"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L223)

<a id="gate-171a40d0136153da"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 212 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L212)

<a id="gate-225e6bbfc6e09526"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L212)

<a id="gate-8e5ab4a5970f6d2c"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@147f5673 第 212 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L212)

## sm120_blockscaled_mma_builder · `CollectiveBuilder`

<a id="gate-fdca3d3af990a4a6"></a> 以下任选一项：（`IsGroupedGemmKernel` 必须为假）；（`KernelPtrArrayTmaWarpSpecializedCooperative`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelScheduleAuto`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`BuilderScheduleTag` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L233)

<a id="gate-74f73361a11fa0f7"></a> 以下任选一项：（`IsGroupedGemmKernel` 必须为假）；（`KernelPtrArrayTmaWarpSpecializedCooperative`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelScheduleAuto`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`BuilderScheduleTag` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 224 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L224)

<a id="gate-7c67bf30328e6bef"></a> 以下任选一项：（`IsGroupedGemmKernel` 必须为假）；（`KernelPtrArrayTmaWarpSpecializedCooperative`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelScheduleAuto`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`BuilderScheduleTag` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 229 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L229)

<a id="gate-16d4adc85ea01f80"></a> 以下任选一项：（`IsGroupedGemmKernel` 必须为假）；（`KernelPtrArrayTmaWarpSpecializedCooperative`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelScheduleAuto`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`BuilderScheduleTag` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 229 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L229)

<a id="gate-423889e342d2e3f5"></a> 以下任选一项：（`IsGroupedGemmKernel` 必须为假）；（`KernelPtrArrayTmaWarpSpecializedCooperative`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelScheduleAuto`、`BuilderScheduleTag` 必须满足“为后者的基类”）；（`KernelPtrArrayTmaWarpSpecializedPingpong`、`BuilderScheduleTag` 必须满足“为后者的基类”）。 [cutlass@b46b16d0 第 226 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L226)

<a id="gate-6afe297a2e4061c1"></a> `SFVectorSize` 必须等于 `detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::SfVectorSize`。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L94)

<a id="gate-8667b9bce95501d7"></a> `SFVectorSize` 必须等于 `detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::SfVectorSize`。 [hpc-ops@383b07ad 第 90 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L90)

<a id="gate-dc7e36a4299a686b"></a> `SFVectorSize` 必须等于 `detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::SfVectorSize`。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L90)

<a id="gate-b2d0d6b8b30c8a4c"></a> `SFVectorSize` 必须等于 `detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::SfVectorSize`。 [cutlass@147f5673 第 90 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L90)

<a id="gate-46d08af22430b1bb"></a> `SFVectorSize` 必须等于 `detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::SfVectorSize`。 [cutlass@b46b16d0 第 90 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L90)

<a id="gate-83e81fccdd726002"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@e8ecfad7 第 99 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L99)

<a id="gate-232bcbfd85614c92"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [hpc-ops@383b07ad 第 95 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L95)

<a id="gate-5198058aff579090"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@f3fde583 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L95)

<a id="gate-3a820aa603af4699"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@147f5673 第 95 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L95)

<a id="gate-ebbc95a38871be20"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@b46b16d0 第 95 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L95)

<a id="gate-c4a19d95057040b8"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 89 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L89)

<a id="gate-71e4c66b4d353999"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 85 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L85)

<a id="gate-d8d26a7862dd6667"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L85)

<a id="gate-4b638d0c709717b5"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [cutlass@147f5673 第 85 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L85)

<a id="gate-c95c98944f497d3c"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [cutlass@b46b16d0 第 85 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L85)

<a id="gate-1b3a2b286499b555"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L102)

<a id="gate-eb83c7c69d16f377"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 98 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L98)

<a id="gate-ba8e9351de9b4fda"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L98)

<a id="gate-efd81d6d52cb6e23"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 98 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L98)

<a id="gate-e13019e2a56b9ab7"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@b46b16d0 第 98 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L98)

<a id="gate-108022c18d604776"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L101)

<a id="gate-7a708072ec4fc4e7"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 97 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L97)

<a id="gate-299a464beb8bc128"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L97)

<a id="gate-ea6d111cd33009af"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 97 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L97)

<a id="gate-9c0bf113844f25fb"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@b46b16d0 第 97 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L97)

<a id="gate-d4364aa135bf102b"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@e8ecfad7 第 104 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L104)

<a id="gate-bb143946efcef396"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [hpc-ops@383b07ad 第 100 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L100)

<a id="gate-ba7b7efc070539e2"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L100)

<a id="gate-f183d4f4e60ce754"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@147f5673 第 100 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L100)

<a id="gate-876259cf921b88a1"></a> `size(ClusterShape_MNK{})` 必须等于 `Int<1>{}`。 [cutlass@b46b16d0 第 100 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L100)

<a id="gate-f46878a6182e8142"></a> `size<1>(TileShape_MNK{})` 最小为 `32`。 [hpc-ops@383b07ad 第 101 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L101)

<a id="gate-7129ecb6cad5f4a0"></a> `size<1>(TileShape_MNK{})` 最小为 `32`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L101)

<a id="gate-3931e70664f472ca"></a> `size<1>(TileShape_MNK{})` 最小为 `32`。 [cutlass@147f5673 第 101 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L101)

<a id="gate-87a44f9b9b58d8bb"></a> `size<1>(TileShape_MNK{})` 最小为 `32`。 [cutlass@b46b16d0 第 101 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L101)

<a id="gate-ec86495799c73341"></a> `size<1>(TileShape_MNK{})` 最小为 `8`。 [cutlass@e8ecfad7 第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L105)

## sm120_blockscaled_mma_tma · `::mma`

<a id="gate-3c3dbed212748a52"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 802 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L802)

<a id="gate-c588bc03881f8b10"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 776 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L776)

<a id="gate-26e14e0aeff808b5"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 776 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L776)

<a id="gate-ccd2a0c05aa14e3c"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@147f5673 第 776 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L776)

<a id="gate-1e16866e4cc3e679"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 803 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L803)

<a id="gate-0f95ec4c69fc73b2"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 777 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L777)

<a id="gate-c0e926fb0bd92c71"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 777 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L777)

<a id="gate-dd9b0055e74bd9dd"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@147f5673 第 777 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L777)

<a id="gate-ed33511f7c229701"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 725 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L725)

<a id="gate-ac8dffbf25ef22f1"></a> `FrgTensorC` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 708 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L708)

<a id="gate-0be92cbdf5c491f0"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 708 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L708)

<a id="gate-c61981355145eb2f"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@147f5673 第 708 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L708)

<a id="gate-3c9cb061d70afd11"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 798 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L798)

<a id="gate-4e89ab97d5620461"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [hpc-ops@383b07ad 第 772 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L772)

<a id="gate-866b4a8cd019dcfb"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 772 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L772)

<a id="gate-79b64d32b6f89943"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@147f5673 第 772 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L772)

<a id="gate-1deaa9fc4b2f2d46"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 799 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L799)

<a id="gate-25e9d4d9ef6803cc"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 773 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L773)

<a id="gate-88ee1d63ccf708e4"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 773 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L773)

<a id="gate-f762fd1dc1a24421"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@147f5673 第 773 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L773)

<a id="gate-4d42ee161644cf4d"></a> `tCrSFA 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 807 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L807)

<a id="gate-f63b850132215f60"></a> `tCrSFA 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [hpc-ops@383b07ad 第 781 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L781)

<a id="gate-642b91a0b322064a"></a> `tCrSFA 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 781 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L781)

<a id="gate-d487b0700aa96109"></a> `tCrSFA 的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@147f5673 第 781 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L781)

<a id="gate-9e7cb0f734bc99db"></a> `tCrSFB 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 808 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L808)

<a id="gate-afe050142867daf5"></a> `tCrSFB 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 782 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L782)

<a id="gate-ca2fbeccf67c9b53"></a> `tCrSFB 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 782 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L782)

<a id="gate-e01d707386465542"></a> `tCrSFB 的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@147f5673 第 782 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L782)

<a id="gate-7ff00924d4d4785e"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 796 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L796)

<a id="gate-6109fbaed06a0fe8"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [hpc-ops@383b07ad 第 770 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L770)

<a id="gate-e0137d60fbe9bd55"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 770 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L770)

<a id="gate-901686bbdb2773e9"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@147f5673 第 770 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L770)

<a id="gate-5cce0f8c5b086a93"></a> `tCsSFA 的 mode 1 长度` 必须等于 `tCrSFA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 805 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L805)

<a id="gate-13107c9e62ce5c5f"></a> `tCsSFA 的 mode 1 长度` 必须等于 `tCrSFA_copy_view 的 mode 1 长度`。 [hpc-ops@383b07ad 第 779 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L779)

<a id="gate-80b2d83f96a01a05"></a> `tCsSFA 的 mode 1 长度` 必须等于 `tCrSFA_copy_view 的 mode 1 长度`。 [cutlass@f3fde583 第 779 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L779)

<a id="gate-f48bde6f0d469453"></a> `tCsSFA 的 mode 1 长度` 必须等于 `tCrSFA_copy_view 的 mode 1 长度`。 [cutlass@147f5673 第 779 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L779)

<a id="gate-e93e28e4d63de9ad"></a> `A 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 811 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L811)

<a id="gate-a4984e49053eeaac"></a> `A 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [hpc-ops@383b07ad 第 785 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L785)

<a id="gate-57409e5b633791f4"></a> `A 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@f3fde583 第 785 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L785)

<a id="gate-48ab9103c1cada99"></a> `A 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@147f5673 第 785 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L785)

<a id="gate-98d77907393c9a89"></a> `B 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@e8ecfad7 第 812 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L812)

<a id="gate-08b2b21a92b8a061"></a> `B 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [hpc-ops@383b07ad 第 786 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L786)

<a id="gate-a988e178967b3626"></a> `B 的共享视图的 mode 2 长度` 必须等于 `sSFA 的 mode 2 长度`。 [cutlass@f3fde583 第 786 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L786)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
