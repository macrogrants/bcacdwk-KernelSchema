# PORTABLE collective · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm1xx_common · `::check_input_datatypes`

<a id="gate-c44535d88482a4f9"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 646 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L646)

<a id="gate-722fe4d1a0c9e6fa"></a> `ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [cutlass@147f5673 第 543 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L543)

<a id="gate-837bbdadd5a90b41"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [cutlass@147f5673 第 646 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L646)

<a id="gate-21495d7230050a7a"></a> 以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 533 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L533)

<a id="gate-39484aefe161a2bb"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 609 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L609)

<a id="gate-3d247b2d41c19b33"></a> 以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 532 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L532)

<a id="gate-8552931ea0faa07a"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 608 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L608)

<a id="gate-8e0f57b3448bc575"></a> 以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 532 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L532)

<a id="gate-9eeb518951f56346"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 608 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L608)

<a id="gate-cf734d58d42dcf38"></a> 以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@147f5673 第 532 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L532)

<a id="gate-81d45cbad5d774ee"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSFA`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@147f5673 第 608 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L608)

<a id="gate-5b39656d680452cf"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`detail::find_vector_size<BuilderScheduleTag>()` 必须等于 `SfVectorSizeA`。 [cutlass@e8ecfad7 第 652 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L652)

<a id="gate-f75b3e0102b75308"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，`detail::find_vector_size<BuilderScheduleTag>()` 必须等于 `SfVectorSizeA`。 [cutlass@e8ecfad7 第 662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L662)

<a id="gate-2cdb7c7ca54ff22b"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`detail::find_vector_size<BuilderScheduleTag>()` 必须等于 `SfVectorSizeA`。 [hpc-ops@383b07ad 第 651 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L651)

<a id="gate-4f50ce2b16a361a6"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，`detail::find_vector_size<BuilderScheduleTag>()` 必须等于 `SfVectorSizeA`。 [hpc-ops@383b07ad 第 661 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L661)

<a id="gate-c68d4876a9ee8e67"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`detail::find_vector_size<BuilderScheduleTag>()` 必须等于 `SfVectorSizeA`。 [cutlass@f3fde583 第 651 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L651)

<a id="gate-3fae2c6788a820d2"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，`detail::find_vector_size<BuilderScheduleTag>()` 必须等于 `SfVectorSizeA`。 [cutlass@f3fde583 第 661 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L661)

<a id="gate-1dfe034007252a66"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`detail::find_vector_size<BuilderScheduleTag>()` 必须等于 `SfVectorSizeA`。 [cutlass@147f5673 第 651 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L651)

<a id="gate-ad555fcaef4cd584"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，`detail::find_vector_size<BuilderScheduleTag>()` 必须等于 `SfVectorSizeA`。 [cutlass@147f5673 第 661 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L661)

## sm1xx_common · `::is_2sm`

<a id="gate-446a5a0864e4fb3a"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)` 生效时，`get<0>(TileShape_MNK{})` 必须不同于 `256`。 [cutlass@e8ecfad7 第 702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L702)

<a id="gate-f7c02124bea5a15c"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)` 生效时，`get<0>(TileShape_MNK{})` 必须不同于 `256`。 [hpc-ops@383b07ad 第 701 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L701)

<a id="gate-0e4bc6b8e60cab33"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)` 生效时，`get<0>(TileShape_MNK{})` 必须不同于 `256`。 [cutlass@f3fde583 第 701 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L701)

<a id="gate-f4f8b1a51b950d7d"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)` 生效时，`get<0>(TileShape_MNK{})` 必须不同于 `256`。 [cutlass@147f5673 第 701 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L701)

<a id="gate-e7a97ea04399b057"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)，前项的 else 分支，条件分支 (cute::is_static_v<ClusterShape_MNK> && cute::get<0>(ClusterShape_MNK{}) % 2 == 0)，条件分支 (get<0>(TileShape_MNK{}) == 256)，前项的 else 分支，条件分支 (get<0>(TileShape_MNK{}) == 128)，前项的 else 分支` 生效时，`get<0>(TileShape_MNK{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 714 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L714)

<a id="gate-030c1258486a7836"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)，前项的 else 分支，条件分支 (cute::is_static_v<ClusterShape_MNK> && cute::get<0>(ClusterShape_MNK{}) % 2 == 0)，条件分支 (get<0>(TileShape_MNK{}) == 256)，前项的 else 分支，条件分支 (get<0>(TileShape_MNK{}) == 128)，前项的 else 分支` 生效时，`get<0>(TileShape_MNK{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 713 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L713)

<a id="gate-5d69834b3e683925"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)，前项的 else 分支，条件分支 (cute::is_static_v<ClusterShape_MNK> && cute::get<0>(ClusterShape_MNK{}) % 2 == 0)，条件分支 (get<0>(TileShape_MNK{}) == 256)，前项的 else 分支，条件分支 (get<0>(TileShape_MNK{}) == 128)，前项的 else 分支` 生效时，`get<0>(TileShape_MNK{})` 必须等于 `0`。 [cutlass@f3fde583 第 713 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L713)

<a id="gate-65ace17602521c2b"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (!cute::is_static_v<ClusterShape_MNK>)，前项的 else 分支，条件分支 (cute::is_static_v<ClusterShape_MNK> && cute::get<0>(ClusterShape_MNK{}) % 2 == 0)，条件分支 (get<0>(TileShape_MNK{}) == 256)，前项的 else 分支，条件分支 (get<0>(TileShape_MNK{}) == 128)，前项的 else 分支` 生效时，`get<0>(TileShape_MNK{})` 必须等于 `0`。 [cutlass@147f5673 第 713 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L713)

## sm1xx_common · `::tag_to_umma_major_A`

<a id="gate-6d72953b108ce587"></a> 当 `条件分支 (cute::is_same_v<LayoutA, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutA, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutA>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutA>())，前项的 else 分支` 生效时，`LayoutA 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L110)

<a id="gate-bb4c68de8eb3d97c"></a> 当 `条件分支 (cute::is_same_v<LayoutA, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutA, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutA>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutA>())，前项的 else 分支` 生效时，`LayoutA 的字节数` 必须等于 `0`。 [hpc-ops@383b07ad 第 110 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L110)

<a id="gate-b4a2af3f90c2dda6"></a> 当 `条件分支 (cute::is_same_v<LayoutA, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutA, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutA>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutA>())，前项的 else 分支` 生效时，`LayoutA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L110)

<a id="gate-5498ebbc5eba6900"></a> 当 `条件分支 (cute::is_same_v<LayoutA, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutA, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutA>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutA>())，前项的 else 分支` 生效时，`LayoutA 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 110 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L110)

## sm1xx_common · `::tag_to_umma_major_B`

<a id="gate-d8059fbb0262f916"></a> 当 `条件分支 (cute::is_same_v<LayoutB, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutB, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutB>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutB>())，前项的 else 分支` 生效时，`LayoutB 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L132)

<a id="gate-fee958972a498fe5"></a> 当 `条件分支 (cute::is_same_v<LayoutB, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutB, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutB>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutB>())，前项的 else 分支` 生效时，`LayoutB 的字节数` 必须等于 `0`。 [hpc-ops@383b07ad 第 132 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L132)

<a id="gate-ec23947dd45b804b"></a> 当 `条件分支 (cute::is_same_v<LayoutB, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutB, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutB>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutB>())，前项的 else 分支` 生效时，`LayoutB 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 132 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L132)

<a id="gate-be769ed7f6057916"></a> 当 `条件分支 (cute::is_same_v<LayoutB, cutlass::layout::RowMajor>)，前项的 else 分支，条件分支 (cute::is_same_v<LayoutB, cutlass::layout::ColumnMajor>)，前项的 else 分支，条件分支 (cutlass::detail::is_major<0, LayoutB>())，前项的 else 分支，条件分支 (cutlass::detail::is_major<1, LayoutB>())，前项的 else 分支` 生效时，`LayoutB 的字节数` 必须等于 `0`。 [cutlass@147f5673 第 132 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L132)

## sm1xx_sparse_config · `Sm1xxGemmSparseConfig`

<a id="gate-704aaf24ec7ba4aa"></a> `ElementASparsity{}` 必须等于 `_2{}`。 [cutlass@e8ecfad7 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L103)

<a id="gate-6c32d861d80e948e"></a> `ElementASparsity{}` 必须等于 `_2{}`。 [cutlass@f3fde583 第 103 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L103)

<a id="gate-3918467796f7088c"></a> `TensorEAlignmentK{} / ElementEMmaSparsity{}` 必须等于 `_16{}`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L140)

<a id="gate-ad6adfe473026b6d"></a> `TensorEAlignmentK{} / ElementEMmaSparsity{}` 必须等于 `_16{}`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L140)

<a id="gate-d0484113ce8665b0"></a> `ElementAMma_` 必须满足稀疏元素类型条件。 [cutlass@e8ecfad7 第 54 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L54)

<a id="gate-10a5ce1b6d201fec"></a> `ElementAMma_` 必须满足稀疏元素类型条件。 [cutlass@f3fde583 第 54 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L54)

<a id="gate-8343725dc73804a9"></a> `ElementEMma_` 必须满足稀疏元素类型条件。 [cutlass@e8ecfad7 第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L55)

<a id="gate-0f80ecb0feed2488"></a> `ElementEMma_` 必须满足稀疏元素类型条件。 [cutlass@f3fde583 第 55 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L55)

<a id="gate-5aa6eb238b85cdc9"></a> `int(IsF4) + int(IsF8F6F4) + int(IsI8) + int(IsF16BF16) + int(IsTF32)` 必须等于 `1`。 [cutlass@e8ecfad7 第 92 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L92)

<a id="gate-67ee1dd52daee46f"></a> `int(IsF4) + int(IsF8F6F4) + int(IsI8) + int(IsF16BF16) + int(IsTF32)` 必须等于 `1`。 [cutlass@f3fde583 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L92)

## sm1xx_sparse_config · `Sm1xxGemmSparseConfig::deduce_layoutA_tag`

<a id="gate-7c01c6f0d278330f"></a> 以下任选一项：（`get<0>(StrideA{})` 必须等于 `ElementASparsity{}`）；（`get<1,1>(StrideA{})` 必须等于 `ElementASparsity{}`）。 [cutlass@e8ecfad7 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L219)

<a id="gate-e7a8068bb67aab58"></a> 以下任选一项：（`get<0>(StrideA{})` 必须等于 `ElementASparsity{}`）；（`get<1,1>(StrideA{})` 必须等于 `ElementASparsity{}`）。 [cutlass@f3fde583 第 219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L219)

<a id="gate-2175e74e8827edee"></a> 同时满足：（`get<1,0>(StrideA{})` 必须等于 `1`）；（`get<1,0>(ShapeA{})` 必须等于 `ElementASparsity{}`）。 [cutlass@e8ecfad7 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L217)

<a id="gate-87e0e339d5a6d6d8"></a> 同时满足：（`get<1,0>(StrideA{})` 必须等于 `1`）；（`get<1,0>(ShapeA{})` 必须等于 `ElementASparsity{}`）。 [cutlass@f3fde583 第 217 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L217)

<a id="gate-f5ba780861ae2f91"></a> 同时满足：（`rank(get<1>(ShapeA{}))` 必须等于 `2`）；（`rank(flatten(ShapeA{}))` 必须等于 `4`）。 [cutlass@e8ecfad7 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L215)

<a id="gate-7894b2431b107c1d"></a> 同时满足：（`rank(get<1>(ShapeA{}))` 必须等于 `2`）；（`rank(flatten(ShapeA{}))` 必须等于 `4`）。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L215)

<a id="gate-357b7807789f6a57"></a> 同时满足：（`rank_v<ShapeA>` 必须等于 `3`）；（`depth_v<ShapeA>` 必须等于 `2`）。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L214)

<a id="gate-576042cfb819c27e"></a> 同时满足：（`rank_v<ShapeA>` 必须等于 `3`）；（`depth_v<ShapeA>` 必须等于 `2`）。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L214)

## sm1xx_sparse_config · `Sm1xxGemmSparseConfig::fill_layoutE`

<a id="gate-4f6f28565caca3c1"></a> `TensorEAlignmentK{}` 必须等于 `TensorEAtomK{}`。 [cutlass@e8ecfad7 第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L298)

<a id="gate-350b0c12ad0c3e58"></a> `TensorEAlignmentK{}` 必须等于 `TensorEAtomK{}`。 [cutlass@f3fde583 第 298 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L298)

<a id="gate-a53b0cf6dfd53922"></a> `TensorEAlignmentM{}` 必须等于 `TensorEAtomM{}`。 [cutlass@e8ecfad7 第 297 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L297)

<a id="gate-75cb4e3e74319296"></a> `TensorEAlignmentM{}` 必须等于 `TensorEAtomM{}`。 [cutlass@f3fde583 第 297 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L297)

[返回PORTABLE collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
