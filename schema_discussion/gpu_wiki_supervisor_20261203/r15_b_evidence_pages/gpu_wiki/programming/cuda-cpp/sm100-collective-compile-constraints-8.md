# SM100 collective · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_common · `::sm100_make_trivial_mixed_input_tiled_mma`

<a id="gate-da3661b3ee646d37"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule1Sm, KernelScheduleType> )，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule2Sm, KernelScheduleType>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 770 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L770)

## sm100_common · `::sm100_reduced_smem_capacity_bytes`

<a id="gate-64994ca440b54311"></a> 当 `条件分支 (cute::is_same_v<ArchTag, arch::Sm100>)，前项的 else 分支，条件分支 (cute::is_same_v<ArchTag, arch::Sm103>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L198)

<a id="gate-9b2e2b9b7afdd2f5"></a> 当 `条件分支 (cute::is_same_v<ArchTag, arch::Sm100>)，前项的 else 分支，条件分支 (cute::is_same_v<ArchTag, arch::Sm103>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1007 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L1007)

<a id="gate-2dd41b82c623f264"></a> 当 `条件分支 (cute::is_same_v<ArchTag, arch::Sm100>)，前项的 else 分支，条件分支 (cute::is_same_v<ArchTag, arch::Sm103>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@b46b16d0 第 1012 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L1012)

## sm100_common · `::sm100_simt_f32_warp_shape_mnk_selector`

<a id="gate-dedd2c1fdc3f5563"></a> `CtaShape_M` 可被 `32` 整除。 [cutlass@e8ecfad7 第 782 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L782)

<a id="gate-7dfb828a2ac52a8a"></a> `CtaShape_M` 可被 `32` 整除。 [hpc-ops@383b07ad 第 787 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L787)

<a id="gate-2cb0b76699e5385a"></a> `CtaShape_M` 可被 `32` 整除。 [cutlass@f3fde583 第 651 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L651)

<a id="gate-cfc18d785d825eb8"></a> `CtaShape_M` 可被 `32` 整除。 [cutlass@147f5673 第 651 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L651)

<a id="gate-6789f0c13d9dc4a9"></a> `CtaShape_M` 可被 `32` 整除。 [cutlass@b46b16d0 第 787 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L787)

<a id="gate-a2583a514a49c1e4"></a> `CtaShape_N` 可被 `32` 整除。 [cutlass@e8ecfad7 第 783 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L783)

<a id="gate-39641bddfcfdf9bd"></a> `CtaShape_N` 可被 `32` 整除。 [hpc-ops@383b07ad 第 788 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L788)

<a id="gate-4f559bed277f3ab3"></a> `CtaShape_N` 可被 `32` 整除。 [cutlass@f3fde583 第 652 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L652)

<a id="gate-e0c6c4ba42da619e"></a> `CtaShape_N` 可被 `32` 整除。 [cutlass@147f5673 第 652 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L652)

<a id="gate-bf26e9a235520daf"></a> `CtaShape_N` 可被 `32` 整除。 [cutlass@b46b16d0 第 788 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L788)

## sm100_common · `::sm100_smem_selector`

<a id="gate-aa848a9c32351e29"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 87 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L87)

<a id="gate-3d60cc323fe873b4"></a> `BLK_K0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 87 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L87)

<a id="gate-7530fa9bc1f88e26"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@f3fde583 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L87)

<a id="gate-1afe8bd5603be2d1"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@147f5673 第 87 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L87)

<a id="gate-deda45b2751800c6"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@b46b16d0 第 87 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L87)

<a id="gate-4090888c386aaf62"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@df18f5e4 第 158 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L158)

<a id="gate-93e6a777649fb003"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L129)

<a id="gate-b9dd01c8e43a2128"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L129)

<a id="gate-35eae05ba931a731"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L129)

<a id="gate-9babbc3604e4a2b9"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@147f5673 第 129 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L129)

<a id="gate-e3895ddb3d767438"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@b46b16d0 第 129 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L129)

<a id="gate-0ca1fbd16079dbdf"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 200 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L200)

<a id="gate-45027dd6dddf7d2b"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 86 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L86)

<a id="gate-5b2ee270ed99242f"></a> `BLK_MN0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 86 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L86)

<a id="gate-977c016fc5c5f339"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@f3fde583 第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L86)

<a id="gate-162b942ef024faef"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@147f5673 第 86 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L86)

<a id="gate-b451b1bf8b0314ae"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@b46b16d0 第 86 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L86)

<a id="gate-b0a9d0f2fa11e0c3"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@df18f5e4 第 157 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L157)

<a id="gate-0a25f393c08ea3fb"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L110)

<a id="gate-ecf7a9f77778b7fd"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 110 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L110)

<a id="gate-6ba626f280947af8"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L110)

<a id="gate-cf6e12f2ff49eb31"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@147f5673 第 110 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L110)

<a id="gate-1edac7e9a039cbae"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@b46b16d0 第 110 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L110)

<a id="gate-4f68410d41c10620"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 181 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L181)

<a id="gate-e6f52e70e9a72b32"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L92)

<a id="gate-ed9e9112dc1fe062"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_Atom<ElementType>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 92 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L92)

<a id="gate-457ce25056c9b401"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@f3fde583 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L92)

<a id="gate-d82625ac4f969b00"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@147f5673 第 92 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L92)

<a id="gate-cc50bb3ae57dc85f"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@b46b16d0 第 92 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L92)

<a id="gate-66f3690501fad1fc"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4))` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_Atom<ElementType>{})` 必须等于 `0`。 [cutlass@df18f5e4 第 163 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L163)

## sm100_common · `::sm100_smem_selector_sparse`

<a id="gate-d58264a94ebd3e6a"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L149)

<a id="gate-44c5c1450cd28a20"></a> `BLK_K0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 149 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L149)

<a id="gate-50d1eb633beddbd9"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L149)

<a id="gate-638433e0f48e689b"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@147f5673 第 149 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L149)

<a id="gate-98c88506e0e26b1b"></a> `BLK_K0` 可被 `8` 整除。 [cutlass@b46b16d0 第 149 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L149)

<a id="gate-7054fddca470796b"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L191)

<a id="gate-891f8743022d6985"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 191 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L191)

<a id="gate-dcbe9c2eaeae6f85"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L191)

<a id="gate-9dbae4c41e066e75"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@147f5673 第 191 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L191)

<a id="gate-9d81beece2bc004d"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，前项的 else 分支，条件分支 (major == cute::UMMA::Major::K)，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_K0 % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@b46b16d0 第 191 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L191)

<a id="gate-b555fdb29adca269"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@e8ecfad7 第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L148)

<a id="gate-a29c90f840e81ad5"></a> `BLK_MN0` 可被 `8` 整除。 [hpc-ops@383b07ad 第 148 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L148)

<a id="gate-91820ce5ce7fa453"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@f3fde583 第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L148)

<a id="gate-e48b9299c3916592"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@147f5673 第 148 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L148)

<a id="gate-8df78262802a7e37"></a> `BLK_MN0` 可被 `8` 整除。 [cutlass@b46b16d0 第 148 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L148)

<a id="gate-516a549cc1edcd0a"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4 && (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_SpAtom<ElementType, Sparsity{}>{}) == 0)))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L172)

<a id="gate-72780600a517a70e"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4 && (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_SpAtom<ElementType, Sparsity{}>{}) == 0)))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 172 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L172)

<a id="gate-d1ac8cd95413f141"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4 && (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_SpAtom<ElementType, Sparsity{}>{}) == 0)))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L172)

<a id="gate-4e6507948e53400b"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4 && (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_SpAtom<ElementType, Sparsity{}>{}) == 0)))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@147f5673 第 172 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L172)

<a id="gate-d975222be713a4e8"></a> 当 `条件分支 (major == cute::UMMA::Major::MN)，条件分支 ((sizeof(ElementType) == 4 && (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_32B_SpAtom<ElementType, Sparsity{}>{}) == 0)))，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，`BLK_MN0 % size<0>(UMMA::Layout_MN_INTER_SpAtom<ElementType, Sparsity{}>{})` 必须等于 `0`。 [cutlass@b46b16d0 第 172 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L172)

## sm100_common · `::tag_to_umma_major_A`

<a id="gate-4eceab3b36fd119e"></a> 当 `条件分支 (cute::is_same_v<LayoutA, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutA, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutA>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutA>())，前项的 else 分支` 生效时，`LayoutA 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 119 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L119)

## sm100_common · `::tag_to_umma_major_B`

<a id="gate-465922c56bd51853"></a> 当 `条件分支 (cute::is_same_v<LayoutB, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutB, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutB>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutB>())，前项的 else 分支` 生效时，`LayoutB 的字节数` 必须等于 `0`。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_common.inl#L141)

## sm100_cpasync_umma_builder · `CollectiveBuilder`

<a id="gate-588200fe845677a3"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L78)

<a id="gate-e5bbcb16c6b5923b"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 78 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L78)

<a id="gate-1fa0936bfb32dda0"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L74)

<a id="gate-73b7518505a73d9e"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 78 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L78)

## sm100_fmha_fwd_mainloop_tma_warpspecialized · `Sm100FmhaFwdMainloopTmaWarpspecialized`

<a id="gate-ca98c031a9c769db"></a> `TransactionBytesLoadK` 必须等于 `TransactionBytesLoadV`。 [FlashMLA@9241ae3e 第 178 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L178)

<a id="gate-a0a5eb02d53288c0"></a> `TransactionBytesLoadK` 必须等于 `TransactionBytesLoadV`。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L178)

<a id="gate-03a382a17b97cc7e"></a> `TransactionBytesLoadK` 必须等于 `TransactionBytesLoadV`。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L178)

<a id="gate-9409d656ec38c644"></a> `TransactionBytesLoadK` 必须等于 `TransactionBytesLoadV`。 [cutlass@73c59c05 第 178 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L178)

<a id="gate-5ead2c5e9bec5932"></a> `TransactionBytesLoadK` 必须等于 `TransactionBytesLoadV`。 [cutlass@71275920 第 178 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L178)

<a id="gate-1d93734eadf4a635"></a> `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutK{})) * sizeof_bits_v<Element>)` 必须等于 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutV{})) * sizeof_bits_v<Element>)`。 [cutlass@df18f5e4 第 173 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L173)

## sm100_fmha_fwd_mainloop_tma_warpspecialized · `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_epilogue`

<a id="gate-3656f99a12c83ad0"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [FlashMLA@9241ae3e 第 811 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L811)

<a id="gate-32b9656d23244d6e"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [cutlass@e8ecfad7 第 823 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L823)

<a id="gate-cfcf641eaeb3a456"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [flashinfer@0cb2bc9b 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L771)

<a id="gate-aa64006bf32e3e8b"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [cutlass@f3fde583 第 811 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L811)

<a id="gate-27636d119d79e1bf"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [cutlass@73c59c05 第 811 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L811)

<a id="gate-c3b9463efc2f362e"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [cutlass@71275920 第 811 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L811)

<a id="gate-c96e75c96872f5e8"></a> 当 `条件分支 (decltype(stage == _0{})::value)，前项的 else 分支` 生效时，`decltype(stage` 必须等于 `_1{})::value`。 [cutlass@df18f5e4 第 806 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L806)

## sm100_fmha_fwd_mainloop_tma_warpspecialized · `Sm100FmhaFwdMainloopTmaWarpspecialized::correction_rescale`

<a id="gate-df26e5f07fbebee0"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [FlashMLA@9241ae3e 第 902 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L902)

<a id="gate-0703897b931c6de6"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@e8ecfad7 第 914 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L914)

<a id="gate-2543563c0e566ca3"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [flashinfer@0cb2bc9b 第 858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L858)

<a id="gate-9a10bf23c493d25f"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@f3fde583 第 902 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L902)

<a id="gate-7855dd467155163e"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@73c59c05 第 902 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L902)

<a id="gate-1134bcd1fbeeb4d7"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@71275920 第 902 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L902)

<a id="gate-6c62a4462693d50a"></a> `shape(tTMEM_STOREcO)` 必须等于 `shape(tTMEM_LOADcO)`。 [cutlass@df18f5e4 第 897 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L897)

## sm100_fmha_fwd_mainloop_tma_warpspecialized · `Sm100FmhaFwdMainloopTmaWarpspecialized::softmax_step`

<a id="gate-19bbd7405c8a75fd"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [FlashMLA@9241ae3e 第 660 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L660)

<a id="gate-d06a35507875d74c"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@e8ecfad7 第 672 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L672)

<a id="gate-20f837cb1ab0c3cd"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [flashinfer@0cb2bc9b 第 631 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L631)

<a id="gate-1b6e08ab320484e2"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@f3fde583 第 660 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L660)

<a id="gate-68f1bf89cc6f2024"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@73c59c05 第 660 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L660)

<a id="gate-295c4d6dedebd49a"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@71275920 第 660 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L660)

<a id="gate-6903f52254e87d6a"></a> `tTMEM_STORErS_x4 的 mode 1 长度` 必须等于 `_1{}`。 [cutlass@df18f5e4 第 655 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L655)

<a id="gate-845a2c1099f44840"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [FlashMLA@9241ae3e 第 659 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L659)

<a id="gate-27137e87c9cb9939"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@e8ecfad7 第 671 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L671)

<a id="gate-20170e10eb7ab50b"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [flashinfer@0cb2bc9b 第 630 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L630)

<a id="gate-5e44230ac9da2591"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@f3fde583 第 659 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L659)

<a id="gate-e8ea1b10b5b1564c"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@73c59c05 第 659 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L659)

<a id="gate-69102e55cd595017"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@71275920 第 659 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L659)

<a id="gate-f1379f0ba510982d"></a> `tTMEM_STORErS_x4 的 mode 2 长度` 最大为 `_2{}`。 [cutlass@df18f5e4 第 654 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L654)

## sm100_fmha_gen_mainloop_warpspecialized · `Sm100FmhaGenMainloopWarpspecialized`

<a id="gate-9683acea3da1d535"></a> `cutlass::bits_to_bytes(cosize(take<0, 3>(SmemLayoutK{})) * sizeof_bits_v<Element>)` 必须等于 `cutlass::bits_to_bytes(cosize(take<0, 3>(SmemLayoutV{})) * sizeof_bits_v<Element>)`。 [flashinfer@0cb2bc9b 第 160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L160)

<a id="gate-baabb70e66c15e89"></a> `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutK{})) * sizeof_bits_v<Element>)` 必须等于 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutV{})) * sizeof_bits_v<Element>)`。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L182)

<a id="gate-008cf7656934fd6a"></a> `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutK{})) * sizeof_bits_v<Element>)` 必须等于 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutV{})) * sizeof_bits_v<Element>)`。 [cutlass@f3fde583 第 182 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L182)

<a id="gate-c9988b3221b9a67a"></a> `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutK{})) * sizeof_bits_v<Element>)` 必须等于 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutV{})) * sizeof_bits_v<Element>)`。 [cutlass@73c59c05 第 182 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L182)

<a id="gate-d52923467ae9efc6"></a> `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutK{})) * sizeof_bits_v<Element>)` 必须等于 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutV{})) * sizeof_bits_v<Element>)`。 [cutlass@71275920 第 182 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L182)

<a id="gate-f42ec6f2d841c0bc"></a> `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutK{})) * sizeof_bits_v<Element>)` 必须等于 `cutlass::bits_to_bytes(cosize(take<0,3>(SmemLayoutV{})) * sizeof_bits_v<Element>)`。 [cutlass@df18f5e4 第 182 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L182)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
