# SM90 collective · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-084567d360492e"></a> **`CollectiveMma`**。

<a id="type-084567d360492e-874652"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L115)

<a id="type-084567d360492e-32dc8a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L116)

<a id="type-084567d360492e-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L133)

<a id="type-084567d360492e-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L134)

<a id="type-084567d360492e-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L136)

<a id="type-084567d360492e-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L137)

<a id="type-084567d360492e-4bfaaa"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L142)

<a id="type-084567d360492e-b77a8a"></a> 坐标步长 `NonVoidStrideScale` 在此特化采用 `conditional_t<is_void_v<StrideScale>, Stride<_1, int64_t, int64_t>, StrideScale>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L144)

<a id="type-084567d360492e-4f4edc"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L165)

<a id="type-084567d360492e-d61e70"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<DefaultCopy, NonVoidElementScale>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L173)

<a id="type-084567d360492e-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L184)

<a id="type-084567d360492e-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L185)

<a id="type-084567d360492e-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L192)

<a id="type-084567d360492e-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L193)

<a id="type-084567d360492e-9f4e12"></a> 元素或操作数表示 `RealInternalElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L194)

<a id="type-084567d360492e-27d8dd"></a> 元素或操作数表示 `RealInternalElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L195)

<a id="type-084567d360492e-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L196)

<a id="type-084567d360492e-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L197)

<a id="type-084567d360492e-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L198)

<a id="type-084567d360492e-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L199)

<a id="type-084567d360492e-0f2a69"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, InternalElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L207)

<a id="type-084567d360492e-a7d76f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync< DispatchPolicy::Stages>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L211)

<a id="type-084567d360492e-1f51e3"></a> `SmemLayoutAtomScale` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(InternalSmemLayoutAtomA{})), Int<1>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L217)

<a id="type-084567d360492e-f09a0e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `decltype(make_shape(shape<0>(TileShape{}), shape<1>(SmemLayoutAtomScale{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L218)

<a id="type-084567d360492e-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L266)

<a id="type-aab3a81e745090"></a> **`CollectiveMma`**。

<a id="type-aab3a81e745090-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L111)

<a id="type-aab3a81e745090-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L112)

<a id="type-aab3a81e745090-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L151)

<a id="type-aab3a81e745090-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L152)

<a id="type-987b4adabf4beb"></a> **`CollectiveMma`**。

<a id="type-987b4adabf4beb-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L113)

<a id="type-987b4adabf4beb-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L114)

<a id="type-7a7f3b41011921"></a> **`CollectiveMma`**。

<a id="type-7a7f3b41011921-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L105)

<a id="type-7a7f3b41011921-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L116)

<a id="type-7a7f3b41011921-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L117)

<a id="type-7a7f3b41011921-b1a696"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementBlockScale>, ElementBlockScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L154)

<a id="type-7a7f3b41011921-bd6bfd"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementBlockScale>, ElementBlockScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L155)

<a id="type-7a7f3b41011921-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L158)

<a id="type-7a7f3b41011921-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L159)

<a id="type-de7f465cdeec01"></a> **`CollectiveMma`**。

<a id="type-de7f465cdeec01-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L110)

<a id="type-de7f465cdeec01-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L111)

<a id="type-de7f465cdeec01-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L150)

<a id="type-de7f465cdeec01-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L151)

<a id="type-8ee55c5066f83b"></a> **`CollectiveMma`**。

<a id="type-8ee55c5066f83b-938173"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `tuple_element_t<1,StridePairA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L99)

<a id="type-8ee55c5066f83b-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L100)

<a id="type-8ee55c5066f83b-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L101)

<a id="type-8ee55c5066f83b-6ee97d"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `tuple_element_t<1,StridePairB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L104)

<a id="type-8ee55c5066f83b-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L105)

<a id="type-8ee55c5066f83b-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L106)

<a id="type-8ee55c5066f83b-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L109)

<a id="type-8ee55c5066f83b-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L120)

<a id="type-8ee55c5066f83b-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L124)

<a id="type-8ee55c5066f83b-9a7af3"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L165)

<a id="type-8ee55c5066f83b-26b500"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L166)

<a id="type-8ee55c5066f83b-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L187)

<a id="type-8ee55c5066f83b-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L191)

<a id="type-8ee55c5066f83b-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L210)

<a id="type-8ee55c5066f83b-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L211)

<a id="type-e19e282802f53a"></a> **`CollectiveMma`**。

<a id="type-e19e282802f53a-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L111)

<a id="type-e19e282802f53a-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L120)

<a id="type-e19e282802f53a-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L121)

<a id="type-e19e282802f53a-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L128)

<a id="type-e19e282802f53a-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L129)

<a id="type-e19e282802f53a-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L130)

<a id="type-e19e282802f53a-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L131)

<a id="type-e19e282802f53a-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L132)

<a id="type-e19e282802f53a-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L133)

<a id="type-e19e282802f53a-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L139)

<a id="type-e19e282802f53a-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L183)

<a id="type-f6b4b5e314a20f"></a> **`CollectiveMma`**。

<a id="type-f6b4b5e314a20f-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L111)

<a id="type-f6b4b5e314a20f-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L120)

<a id="type-f6b4b5e314a20f-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L121)

<a id="type-f6b4b5e314a20f-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L128)

<a id="type-f6b4b5e314a20f-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L129)

<a id="type-f6b4b5e314a20f-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L130)

<a id="type-f6b4b5e314a20f-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L131)

<a id="type-f6b4b5e314a20f-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L132)

<a id="type-f6b4b5e314a20f-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L133)

<a id="type-f6b4b5e314a20f-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L139)

<a id="type-f6b4b5e314a20f-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L183)

<a id="type-cb663373b4304e"></a> **`CollectiveMma`**。

<a id="type-cb663373b4304e-874652"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L115)

<a id="type-cb663373b4304e-32dc8a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L116)

<a id="type-cb663373b4304e-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L127)

<a id="type-cb663373b4304e-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L128)

<a id="type-cb663373b4304e-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L130)

<a id="type-cb663373b4304e-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L131)

<a id="type-cb663373b4304e-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L134)

<a id="type-cb663373b4304e-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L136)

<a id="type-cb663373b4304e-4bfaaa"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L138)

<a id="type-cb663373b4304e-b77a8a"></a> 坐标步长 `NonVoidStrideScale` 在此特化采用 `conditional_t<is_void_v<StrideScale>, Stride<_1, int64_t, int64_t>, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L139)

<a id="type-cb663373b4304e-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L154)

<a id="type-cb663373b4304e-4f4edc"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L159)

<a id="type-cb663373b4304e-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L164)

<a id="type-cb663373b4304e-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L168)

<a id="type-cb663373b4304e-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L169)

<a id="type-cb663373b4304e-6b0759"></a> 坐标步长 `InternalSwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, InternalStrideA, InternalStrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L170)

<a id="type-cb663373b4304e-65dd51"></a> 坐标步长 `InternalSwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, InternalStrideB, InternalStrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L171)

<a id="type-cb663373b4304e-ba56b0"></a> 共享内存映射 `SwappedSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L172)

<a id="type-cb663373b4304e-77556a"></a> 共享内存映射 `SwappedSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L173)

<a id="type-cb663373b4304e-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L180)

<a id="type-cb663373b4304e-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L181)

<a id="type-cb663373b4304e-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L182)

<a id="type-cb663373b4304e-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L183)

<a id="type-cb663373b4304e-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L184)

<a id="type-cb663373b4304e-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L185)

<a id="type-cb663373b4304e-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L194)

<a id="type-cb663373b4304e-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L195)

<a id="type-cb663373b4304e-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L197)

<a id="type-cb663373b4304e-3da8d9"></a> `SmemLayoutAtomScale` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(SwappedSmemLayoutAtomA{})), Int<1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L203)

<a id="type-cb663373b4304e-f09a0e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `decltype(make_shape(shape<0>(TileShape{}), shape<1>(SmemLayoutAtomScale{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L204)

<a id="type-cb663373b4304e-d75e8c"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomA{}, select<0,2>(TileShape{}), InternalSwappedStrideA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L219)

<a id="type-cb663373b4304e-f17953"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomB{}, select<1,2>(TileShape{}), InternalSwappedStrideB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L220)

<a id="type-dfb5f62575aad6"></a> **`CollectiveMma`**。

<a id="type-dfb5f62575aad6-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L110)

<a id="type-dfb5f62575aad6-cf7430"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L111)

<a id="type-dfb5f62575aad6-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L123)

<a id="type-dfb5f62575aad6-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L126)

<a id="type-6c4323f2f42a59"></a> **`CollectiveMma`**。

<a id="type-6c4323f2f42a59-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L111)

<a id="type-6c4323f2f42a59-cf7430"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L112)

<a id="type-6c4323f2f42a59-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L124)

<a id="type-6c4323f2f42a59-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L127)

<a id="type-872dd18b42d415"></a> **`CollectiveMma`**。

<a id="type-872dd18b42d415-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L110)

<a id="type-872dd18b42d415-8461de"></a> 全局搬运的 tile 映射 `InternalGmemTiledCopyA` 在此特化采用 `conditional_t<!SwapAB, GmemTiledCopyA, GmemTiledCopyB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L118)

<a id="type-872dd18b42d415-206ca7"></a> 全局搬运的 tile 映射 `InternalGmemTiledCopyB` 在此特化采用 `conditional_t<!SwapAB, GmemTiledCopyB, GmemTiledCopyA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L119)

<a id="type-872dd18b42d415-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L120)

<a id="type-872dd18b42d415-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L121)

<a id="type-872dd18b42d415-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L128)

<a id="type-872dd18b42d415-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L129)

<a id="type-872dd18b42d415-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L130)

<a id="type-872dd18b42d415-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L131)

<a id="type-872dd18b42d415-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L132)

<a id="type-872dd18b42d415-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L133)

<a id="type-872dd18b42d415-cf7430"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L139)

<a id="type-872dd18b42d415-dc6720"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( InternalSmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L151)

<a id="type-872dd18b42d415-629c96"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( InternalSmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L154)

<a id="type-872dd18b42d415-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L172)

<a id="type-872dd18b42d415-12d082"></a> 共享内存映射 `GmmaSmemLayoutB` 在此特化采用 `decltype(tile_to_shape( GmmaSmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L176)

<a id="type-34f7721aa2e8e2"></a> **`CollectiveMmaArrayMixedInput`**。

<a id="type-34f7721aa2e8e2-874652"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L74)

<a id="type-34f7721aa2e8e2-32dc8a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L75)

<a id="type-34f7721aa2e8e2-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L89)

<a id="type-34f7721aa2e8e2-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L90)

<a id="type-34f7721aa2e8e2-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L93)

<a id="type-34f7721aa2e8e2-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L95)

<a id="type-34f7721aa2e8e2-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L98)

<a id="type-34f7721aa2e8e2-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L100)

<a id="type-34f7721aa2e8e2-4bfaaa"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L102)

<a id="type-34f7721aa2e8e2-b77a8a"></a> 坐标步长 `NonVoidStrideScale` 在此特化采用 `conditional_t<is_void_v<StrideScale>, Stride<_1, int64_t, int64_t>, StrideScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L103)

<a id="type-34f7721aa2e8e2-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L130)

<a id="type-34f7721aa2e8e2-4f4edc"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L135)

<a id="type-34f7721aa2e8e2-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L140)

<a id="type-34f7721aa2e8e2-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L144)

<a id="type-34f7721aa2e8e2-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L145)

<a id="type-34f7721aa2e8e2-6b0759"></a> 坐标步长 `InternalSwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, InternalStrideA, InternalStrideB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L146)

<a id="type-34f7721aa2e8e2-65dd51"></a> 坐标步长 `InternalSwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, InternalStrideB, InternalStrideA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L147)

<a id="type-34f7721aa2e8e2-ba56b0"></a> 共享内存映射 `SwappedSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L148)

<a id="type-34f7721aa2e8e2-77556a"></a> 共享内存映射 `SwappedSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L149)

<a id="type-34f7721aa2e8e2-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L156)

<a id="type-34f7721aa2e8e2-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L158)

<a id="type-34f7721aa2e8e2-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L160)

<a id="type-34f7721aa2e8e2-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L161)

<a id="type-34f7721aa2e8e2-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L162)

<a id="type-34f7721aa2e8e2-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L163)

<a id="type-34f7721aa2e8e2-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L172)

<a id="type-34f7721aa2e8e2-adff70"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L173)

<a id="type-34f7721aa2e8e2-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L177)

<a id="type-34f7721aa2e8e2-3da8d9"></a> `SmemLayoutAtomScale` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(SwappedSmemLayoutAtomA{})), Int<1>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L183)

<a id="type-34f7721aa2e8e2-f09a0e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `decltype(make_shape(shape<0>(TileShape{}), shape<1>(SmemLayoutAtomScale{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L185)

<a id="type-34f7721aa2e8e2-2da9cb"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>( SwappedSmemLayoutAtomA{}, select<0, 2>(TileShape{}), InternalSwappedStrideA{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L209)

<a id="type-34f7721aa2e8e2-b73221"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>( SwappedSmemLayoutAtomB{}, select<1, 2>(TileShape{}), InternalSwappedStrideB{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L211)

<a id="type-84926bb1a4b33d"></a> **`CollectiveMmaGated`**。

<a id="type-84926bb1a4b33d-ad5a14"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `conditional_t<SwapAB, ElementA_, ElementB_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L72)

<a id="type-84926bb1a4b33d-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L76)

<a id="type-84926bb1a4b33d-63352b"></a> 共享内存映射 `SmemLayoutAux` 在此特化采用 `conditional_t<SwapAB, SmemLayoutA, SmemLayoutB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L104)

<a id="type-84926bb1a4b33d-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L123)

<a id="type-84926bb1a4b33d-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L125)

<a id="type-84926bb1a4b33d-9e592b"></a> 元素或操作数表示 `InternalElementAux` 在此特化采用 `conditional_t<SwapAB, InternalElementA, InternalElementB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized.hpp#L127)

<a id="type-15f5e7b8c14e2a"></a> **`CollectiveMmaGated`**。

<a id="type-15f5e7b8c14e2a-ad5a14"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `conditional_t<SwapAB, ElementA_, ElementB_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L75)

<a id="type-15f5e7b8c14e2a-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L79)

<a id="type-15f5e7b8c14e2a-63352b"></a> 共享内存映射 `SmemLayoutAux` 在此特化采用 `conditional_t<SwapAB, SmemLayoutA, SmemLayoutB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_gated_tma_gmma_ss_warpspecialized_fp8.hpp#L107)

<a id="type-b8db9c5ce70247"></a> **`CollectiveMmaInterleaved`**。

<a id="type-b8db9c5ce70247-874652"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L88)

<a id="type-b8db9c5ce70247-32dc8a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L89)

<a id="type-b8db9c5ce70247-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L109)

<a id="type-b8db9c5ce70247-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L110)

<a id="type-b8db9c5ce70247-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L113)

<a id="type-b8db9c5ce70247-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L115)

<a id="type-b8db9c5ce70247-4bfaaa"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L120)

<a id="type-b8db9c5ce70247-b77a8a"></a> 坐标步长 `NonVoidStrideScale` 在此特化采用 `conditional_t<is_void_v<StrideScale>, Stride<_1, int64_t, int64_t>, StrideScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L123)

<a id="type-b8db9c5ce70247-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L139)

<a id="type-b8db9c5ce70247-4f4edc"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L146)

<a id="type-b8db9c5ce70247-d61e70"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<DefaultCopy, NonVoidElementScale>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L154)

<a id="type-b8db9c5ce70247-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L158)

<a id="type-b8db9c5ce70247-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L159)

<a id="type-b8db9c5ce70247-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L166)

<a id="type-b8db9c5ce70247-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L168)

<a id="type-b8db9c5ce70247-9f4e12"></a> 元素或操作数表示 `RealInternalElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L170)

<a id="type-b8db9c5ce70247-27d8dd"></a> 元素或操作数表示 `RealInternalElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L171)

<a id="type-b8db9c5ce70247-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L172)

<a id="type-b8db9c5ce70247-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L173)

<a id="type-b8db9c5ce70247-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L174)

<a id="type-b8db9c5ce70247-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L175)

<a id="type-b8db9c5ce70247-0f2a69"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, InternalElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L183)

<a id="type-b8db9c5ce70247-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L187)

<a id="type-b8db9c5ce70247-1f51e3"></a> `SmemLayoutAtomScale` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(InternalSmemLayoutAtomA{})), Int<1>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L195)

<a id="type-b8db9c5ce70247-f09a0e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `decltype(make_shape(shape<0>(TileShape{}), shape<1>(SmemLayoutAtomScale{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L197)

<a id="type-b8db9c5ce70247-618a1f"></a> 坐标到存储偏移的映射 `Layout_Interleave` 在此特化采用 `decltype(composition( SmemLayoutA{}.layout_a(), SmemLayoutA{}.offset(), get_smem_interleave_layout<InternalElementA, InternalElementB, TileShape>()))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L228)

<a id="type-7530aeaffad67a"></a> **`CollectiveStoreTma`**。

<a id="type-7530aeaffad67a-d4056c"></a> tile 几何 `TileShape_MN` 在此特化采用 `decltype(select<0, 1>(TileShape_MNK{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L85)

<a id="type-7530aeaffad67a-36a2f0"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, make_shape(SizeM{}, SizeN{}, Int<Stages>{}), conditional_t<is_m_major_O, Step<_2, _1, _3>, Step<_1, _2, _3>>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L101)

<a id="type-fd541775d684d6"></a> **`CollectiveStoreTma`**。条件 `编译分支 0`。

<a id="type-fd541775d684d6-5d7230"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(epilogue::collective::detail::sm90_get_epilogue_smem_swizzle_layout_atom< StrideO, ElementO, TileShape_MN>())`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L94)

<a id="type-a8d9e05a3ec101"></a> **`CollectiveStoreTma`**。条件 `编译分支 0，前项的 else 分支`。

<a id="type-a8d9e05a3ec101-e9e04d"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `GMMA::Layout_MN_SW32_Atom<SmemElementO>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/store_tma.hpp#L98)

<a id="type-1a815c196af27e"></a> **`FlatMainloopTmaWarpSpecializedKdaFwd`**。

<a id="type-1a815c196af27e-644ee9"></a> 元素或操作数表示 `ElementAccumulatorO` 在此特化采用 `ElementAccumulatorQK`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L73)

<a id="type-1a815c196af27e-01809a"></a> 元素或操作数表示 `ElementO` 在此特化采用 `Element`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L75)

<a id="type-1a815c196af27e-674932"></a> 元素或操作数表示 `ElementAlpha` 在此特化采用 `float`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L76)

<a id="type-1a815c196af27e-9e47be"></a> 元素或操作数表示 `ElementBeta` 在此特化采用 `float`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L77)

<a id="type-1a815c196af27e-7afcbc"></a> 元素或操作数表示 `ElementBetaGmem` 在此特化采用 `find_option_t<Tag::kElementBetaGmem, float, Options>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L78)

<a id="type-1a815c196af27e-3e8f34"></a> 元素或操作数表示 `ElementGatedMMA` 在此特化采用 `tfloat32_t`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L79)

<a id="type-1a815c196af27e-872cb5"></a> 坐标到存储偏移的映射 `LayoutAlpha` 在此特化采用 `LayoutQ_`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L87)

<a id="type-1a815c196af27e-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L120)

<a id="type-1a815c196af27e-146926"></a> 流水级 `StagesK` 在此特化采用 `gemm::collective::StageCount<StageCountK>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L121)

<a id="type-1a815c196af27e-fe8380"></a> 流水级 `StagesV` 在此特化采用 `gemm::collective::StageCount<StageCountV>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L122)

<a id="type-1a815c196af27e-3f4e89"></a> 流水级 `StagesQ_K_Scaled` 在此特化采用 `gemm::collective::StageCount<2>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L123)

<a id="type-1a815c196af27e-ff4158"></a> 流水级 `StagesO` 在此特化采用 `gemm::collective::StageCount<1>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L124)

<a id="type-1a815c196af27e-4a08d8"></a> 流水级 `StagesQK` 在此特化采用 `gemm::collective::StageCount<2>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L127)

<a id="type-1a815c196af27e-8bdee4"></a> 流水级 `StagesKK` 在此特化采用 `gemm::collective::StageCount<2>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L128)

<a id="type-1a815c196af27e-537d7a"></a> 流水级 `StagesAlpha` 在此特化采用 `gemm::collective::StageCount<2>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L130)

<a id="type-1a815c196af27e-a2765b"></a> 流水级 `StagesBeta` 在此特化采用 `gemm::collective::StageCount<2>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L131)

<a id="type-1a815c196af27e-275b75"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(make_shape(BlkSeqQ, BlkSeqKV, HeadSizeQK))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L143)

<a id="type-1a815c196af27e-130f8f"></a> tile 几何 `TileShapeQK_Half` 在此特化采用 `decltype(make_shape(BlkSeqQ, BlkSeqKV, HeadSizeHalf{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L145)

<a id="type-1a815c196af27e-c95f05"></a> tile 几何 `TileShapeQK_Quar` 在此特化采用 `decltype(make_shape(BlkSeqQ, BlkSeqKV, HeadSizeQuar{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L146)

<a id="type-1a815c196af27e-ccbff9"></a> tile 几何 `TileShapeKK` 在此特化采用 `decltype(make_shape(BlkSeqKV, BlkSeqKV, HeadSizeQK))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L147)

<a id="type-1a815c196af27e-1a056b"></a> tile 几何 `TileShapeKV` 在此特化采用 `decltype(make_shape(HeadSizeV, HeadSizeQK, BlkSeqKV))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L148)

<a id="type-1a815c196af27e-13c225"></a> tile 几何 `TileShapeO2` 在此特化采用 `decltype(make_shape(HeadSizeV, BlkSeqQ, BlkSeqKV))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L151)

<a id="type-1a815c196af27e-f1dc68"></a> tile 几何 `TileShapeO1` 在此特化采用 `decltype(make_shape(HeadSizeV, BlkSeqQ, HeadSizeQK))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L152)

<a id="type-1a815c196af27e-4ea5bb"></a> 流水级 `DummyStages` 在此特化采用 `gemm::collective::StageCount<2>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L160)

<a id="type-1a815c196af27e-c42433"></a> `AtomLayoutQK` 的坐标映射在该实例绑定为 `Layout<Shape<Int<BlkSeqQ / 64>, _1, _1>>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L181)

<a id="type-1a815c196af27e-bbc3ff"></a> 矩阵乘加路径 `TiledMmaQK_RS` 在此特化采用 `decltype(make_tiled_mma( decltype(GMMA::rs_op_selector<Element, Element, ElementAccumulatorQK, TileShapeQK>()){}, AtomLayoutQK{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L182)

<a id="type-1a815c196af27e-71344a"></a> 矩阵乘加路径 `TiledMmaQK_RS_Quar` 在此特化采用 `decltype(make_tiled_mma( decltype(GMMA::rs_op_selector<Element, Element, ElementAccumulatorQK, TileShapeQK_Quar>()){}, AtomLayoutQK{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L185)

<a id="type-1a815c196af27e-4dabca"></a> 共享内存映射 `SmemLayoutAlphaAtom` 在此特化采用 `GMMA::Layout_K_SW128_Atom<ElementAlpha>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L205)

<a id="type-1a815c196af27e-1a36a1"></a> 共享内存映射 `SmemLayoutAlpha_SD` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAlphaAtom{}, make_shape( shape<1>(TileShapeQK{}), shape<2>(TileShapeQK{}), Int<StagesAlpha::value>{})))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L206)

<a id="type-1a815c196af27e-d7abc0"></a> `GmemShapeAlpha` 的形状在该实例绑定为 `Shape<int64_t, int32_t, int32_t>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L212)

<a id="type-1a815c196af27e-9f191a"></a> `GmemStrideAlpha` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int32_t>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L213)

<a id="type-1a815c196af27e-d44a6b"></a> `GmemLayoutAlpha` 的坐标映射在该实例绑定为 `Layout<GmemShapeAlpha, GmemStrideAlpha>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L214)

<a id="type-1a815c196af27e-4e2736"></a> 全局搬运的 tile 映射 `GmemTiledCopyAlpha` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L215)

<a id="type-1a815c196af27e-684368"></a> 共享内存映射 `SmemLayoutQ_SD` 在此特化采用 `decltype(unstage_smem_layout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StagesQ::value>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L224)

<a id="type-1a815c196af27e-8f758f"></a> 共享内存映射 `SmemLayoutQ_K_Scaled_SD` 在此特化采用 `decltype(unstage_smem_layout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StagesQ_K_Scaled::value>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L226)

<a id="type-1a815c196af27e-c4c28c"></a> 共享内存映射 `SmemLayoutK_DS` 在此特化采用 `decltype(unstage_smem_layout(typename CollectiveMmaKV_G2S::SmemLayoutB{}, Int<StagesK::value>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L228)

<a id="type-1a815c196af27e-dbf4cd"></a> 共享内存映射 `SmemLayoutQ_K_Scaled_DS` 在此特化采用 `decltype(unstage_smem_layout(typename CollectiveMmaKV_G2S::SmemLayoutB{}, Int<StagesQ_K_Scaled::value>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L230)

<a id="type-1a815c196af27e-246993"></a> 共享内存映射 `SmemLayoutV_DS` 在此特化采用 `decltype(unstage_smem_layout(typename CollectiveMmaKV_G2S::SmemLayoutA{}, Int<StagesV::value>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L232)

<a id="type-1a815c196af27e-5c8ffa"></a> 坐标到存储偏移的映射 `RefLayoutV` 在此特化采用 `decltype(make_layout(select<0, 2>(TileShapeKV{}), LayoutRight{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L236)

<a id="type-1a815c196af27e-6bf15e"></a> 坐标到存储偏移的映射 `RefLayoutKV` 在此特化采用 `decltype(make_layout(select<0, 1>(TileShapeKV{}), LayoutRight{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L252)

<a id="type-1a815c196af27e-7b2a4b"></a> 坐标到存储偏移的映射 `DesiredLayoutQK` 在此特化采用 `decltype(make_layout(select<0, 1>(TileShapeQK{}), LayoutRight{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L269)

<a id="type-1a815c196af27e-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L285)

<a id="type-1a815c196af27e-8e961d"></a> 矩阵乘加路径 `TiledMmaKV` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaKV::TiledMma{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L286)

<a id="type-1a815c196af27e-da01a3"></a> 矩阵乘加路径 `TiledMmaO1` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaO1::TiledMma{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L287)

<a id="type-1a815c196af27e-f0980d"></a> 矩阵乘加路径 `TiledMmaO2` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaO2::TiledMma{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L288)

<a id="type-1a815c196af27e-fcf3ae"></a> 共享内存映射 `QKSmemLayoutQ` 在此特化采用 `SmemLayoutQ_SD`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L306)

<a id="type-1a815c196af27e-b078ca"></a> 共享内存映射 `QKSmemLayoutK` 在此特化采用 `decltype(select_layout<1, 0, 2>(SmemLayoutK_DS{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L307)

<a id="type-1a815c196af27e-0506b5"></a> 共享内存映射 `QKScaledSmemLayoutQ` 在此特化采用 `SmemLayoutQ_K_Scaled_SD`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L308)

<a id="type-1a815c196af27e-266dc3"></a> 共享内存映射 `KVSmemLayoutK` 在此特化采用 `SmemLayoutK_DS`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L310)

<a id="type-1a815c196af27e-651d35"></a> 共享内存映射 `KVSmemLayoutV` 在此特化采用 `SmemLayoutV_DS`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L311)

<a id="type-1a815c196af27e-0462b6"></a> 共享内存映射 `QKScaledSmemLayoutKt` 在此特化采用 `SmemLayoutQ_K_Scaled_DS`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L312)

<a id="type-1a815c196af27e-3d501a"></a> 共享内存映射 `QKQSmemLayoutAlpha` 在此特化采用 `SmemLayoutAlpha_SD`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L314)

<a id="type-1a815c196af27e-07a82e"></a> 共享内存映射 `QKKSmemLayoutAlpha` 在此特化采用 `decltype(select_layout<1, 0, 2>(SmemLayoutAlpha_SD{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L315)

<a id="type-1a815c196af27e-256af3"></a> 共享内存映射 `KKTKSmemLayoutAlpha` 在此特化采用 `SmemLayoutAlpha_SD`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L316)

<a id="type-1a815c196af27e-6ae36d"></a> 共享内存映射 `KKTKTSmemLayoutAlpha` 在此特化采用 `decltype(select_layout<1, 0, 2>(SmemLayoutAlpha_SD{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L317)

<a id="type-1a815c196af27e-db38e4"></a> 共享内存映射 `SmemLayoutQK` 在此特化采用 `decltype(tile_to_shape( GMMA::Layout_K_INTER_Atom<Element>{}, flatten(make_shape(select<0, 1>(TileShapeQK{}), Int<StagesQK::value>{})), Step<_1, _2, _3>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L320)

<a id="type-1a815c196af27e-90852a"></a> 共享内存映射 `SmemLayoutKK` 在此特化采用 `decltype(tile_to_shape( GMMA::Layout_K_INTER_Atom<Element>{}, flatten(make_shape(select<0, 1>(TileShapeQK{}), Int<StagesQK::value>{})), Step<_1, _2, _3>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L326)

<a id="type-1a815c196af27e-cacbc6"></a> 元素或操作数表示 `ElementAccumulatorSK` 在此特化采用 `float`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L334)

<a id="type-1a815c196af27e-6b40ca"></a> tile 几何 `TileShapeSK` 在此特化采用 `decltype(make_shape(HeadSizeV, BlkSeqKV, HeadSizeQK))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L335)

<a id="type-1a815c196af27e-a85275"></a> GEMM 选 `cutlass::arch::Sm90` / `cutlass::arch::OpClassTensorOp`。A 为 `Element`，采用 `RefLayoutKV`、元素对齐 `Alignment`；B 为 `Element`，采用 `LayoutK`、对齐 `Alignment`。累加器 `ElementAccumulatorSK`；tile `TileShapeSK`、cluster `ClusterShape`、级数策略 `DummyStages`、调度 `cutlass::gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L336)

<a id="type-1a815c196af27e-252455"></a> 元素或操作数表示 `ElementAccumulatorNewV` 在此特化采用 `float`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L351)

<a id="type-1a815c196af27e-e496b4"></a> tile 几何 `TileShapeNewV` 在此特化采用 `decltype(make_shape(HeadSizeV, BlkSeqKV, BlkSeqKV))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L352)

<a id="type-1a815c196af27e-789898"></a> 坐标到存储偏移的映射 `RefLayoutSK` 在此特化采用 `decltype(make_layout(select<0, 2>(TileShapeNewV{}), LayoutRight{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L353)

<a id="type-1a815c196af27e-15c4d0"></a> 坐标到存储偏移的映射 `DesiredLayoutKK` 在此特化采用 `decltype(make_layout(select<1, 2>(TileShapeNewV{}), LayoutRight{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L354)

<a id="type-1a815c196af27e-72d851"></a> 矩阵乘加路径 `TiledMmaKK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L371)

<a id="type-1a815c196af27e-c567fb"></a> 矩阵乘加路径 `TiledMmaSK` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaSK::TiledMma{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L372)

<a id="type-1a815c196af27e-36420b"></a> 矩阵乘加路径 `TiledMmaNewV` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaNewV::TiledMma{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L373)

<a id="type-1a815c196af27e-da158d"></a> `GmemStrideBeta` 的步幅描述在该实例绑定为 `Stride<int64_t, int32_t>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L377)

<a id="type-1a815c196af27e-6588b2"></a> `GmemLayoutBeta` 的坐标映射在该实例绑定为 `Layout<Shape<int64_t, int32_t>, GmemStrideBeta>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L378)

<a id="type-1a815c196af27e-6c7db4"></a> 共享内存映射 `SmemLayoutAlphaLast` 在此特化采用 `decltype(make_layout(make_shape(HeadSize, Int<StagesAlpha::value>{})))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L381)

<a id="type-1a815c196af27e-e5226d"></a> 共享内存映射 `SmemLayoutBeta` 在此特化采用 `decltype(make_layout(make_shape(BlkSeqQ, Int<StagesBeta::value>{})))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L382)

<a id="type-1a815c196af27e-28f80c"></a> 主循环路径 `MainloopQPipeline` 在此特化采用 `PipelineTmaAsync<StagesQ::value>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L384)

<a id="type-1a815c196af27e-d830db"></a> 主循环路径 `MainloopKPipeline` 在此特化采用 `PipelineTmaAsync<StagesK::value>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L385)

<a id="type-1a815c196af27e-08ade5"></a> 主循环路径 `MainloopVPipeline` 在此特化采用 `PipelineTmaAsync<StagesV::value>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L386)

<a id="type-1a815c196af27e-b14093"></a> 主循环路径 `MainloopAlphaPipeline` 在此特化采用 `std::conditional_t<NeedsAlpha, PipelineTmaAsync<StagesAlpha::value>, Unused>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L387)

<a id="type-1a815c196af27e-d30872"></a> 主循环路径 `MainloopOPipeline` 随 `CollectiveStoreO` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L388)

<a id="type-1a815c196af27e-adadc2"></a> 主循环路径 `MainloopQKPipeline` 在此特化采用 `PipelineAsync<StagesQK::value>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L390)

<a id="type-1a815c196af27e-79cbbc"></a> 主循环路径 `MainloopKKPipeline` 在此特化采用 `PipelineAsync<StagesKK::value>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L391)

<a id="type-1a815c196af27e-535c04"></a> 主循环路径 `MainloopAlphaLastPipeline` 在此特化采用 `std::conditional_t<NeedsAlpha, PipelineAsync<StagesAlpha::value>, Unused>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L393)

<a id="type-1a815c196af27e-bb25d4"></a> 主循环路径 `MainloopBetaPipeline` 在此特化采用 `std::conditional_t<NeedsBeta, PipelineAsync<StagesBeta::value>, Unused>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L396)

<a id="type-c813ea59cc3cca"></a> **`FlatMainloopTmaWarpSpecializedKdaFwd::compute_aux_safe`**。

<a id="type-c813ea59cc3cca-332598"></a> `TileShape_SubChunk` 的形状在该实例绑定为 16×16×32。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1415)

<a id="type-c813ea59cc3cca-44ab25"></a> 矩阵原子类型 `MMA` 在此特化采用 `SM80_16x8x8_F32TF32TF32F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1464)

<a id="type-c813ea59cc3cca-681788"></a> 矩阵乘加路径 `TiledMma_SubChunk` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_1, _2, _1>>{}, TileShape_SubChunk{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1465)

<a id="type-c813ea59cc3cca-73728e"></a> 矩阵原子类型 `MMA_BF16` 在此特化采用 `SM80_16x8x8_F32BF16BF16F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1468)

<a id="type-c813ea59cc3cca-40bc19"></a> 矩阵乘加路径 `TiledMma_BF16_SubChunk` 在此特化采用 `decltype(make_tiled_mma(MMA_BF16{}, Layout<Shape<_1, _2, _1>>{}, TileShape_SubChunk{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/mainloop_kda_fwd.hpp#L1469)

<a id="type-e182e158b90c4e"></a> **`SharedStorage::load`**。

<a id="type-e182e158b90c4e-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L583)

<a id="type-2eeb128a5f38f2"></a> **`SharedStorage::load`**。

<a id="type-2eeb128a5f38f2-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L578)

<a id="type-0d9f8af9ebee03"></a> **`SharedStorage::load`**。

<a id="type-0d9f8af9ebee03-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L583)

<a id="type-025eb2cd3d554d"></a> **`SharedStorage::mma`**。

<a id="type-025eb2cd3d554d-7b6e32"></a> 缩放表示 `NumSplitsM_Scale` 在此特化采用 `conditional_t<ScaleMsPerTile == 1, _1, NumSplitsM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L864)

<a id="type-4dfcd1d1b48207"></a> **`SharedStorage::mma`**。

<a id="type-4dfcd1d1b48207-7b6e32"></a> 缩放表示 `NumSplitsM_Scale` 在此特化采用 `conditional_t<ScaleMsPerTile == 1, _1, NumSplitsM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L864)

<a id="type-39fe5799e9e346"></a> **`Sm90GemmSparseConfig`**。

<a id="type-39fe5799e9e346-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L65)

<a id="type-39fe5799e9e346-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L66)

<a id="type-39fe5799e9e346-dd376a"></a> 元素或操作数表示 `ElementEMmaRaw` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L70)

<a id="type-39fe5799e9e346-62ad98"></a> `ElementEMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L71)

<a id="type-39fe5799e9e346-b3fbcb"></a> 元素或操作数表示 `ElemsARawPerElementAMmaRaw` 在此特化采用 `_1`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L85)

<a id="type-39fe5799e9e346-75dfab"></a> 元素或操作数表示 `ElementASparsity` 在此特化采用 `ElementAMmaSparsity`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L88)

<a id="type-39fe5799e9e346-89aa71"></a> 元素或操作数表示 `ElementEBitsPerChunk` 在此特化采用 `_4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L96)

<a id="type-39fe5799e9e346-81699b"></a> 元素或操作数表示 `ElementEBitsPerElementAMma` 在此特化采用 `conditional_t<IsTF32, _4, _2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L97)

<a id="type-39fe5799e9e346-522a1c"></a> `BlockK` 的编译期表示在该实例绑定为 `Int<512 / sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L104)

<a id="type-39fe5799e9e346-108ef0"></a> `TensorEAtomK` 的编译期表示在该实例绑定为 `Int<size<1>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L122)

<a id="type-39fe5799e9e346-af7bad"></a> `TensorEAtomM` 的编译期表示在该实例绑定为 `Int<size<0>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L123)

<a id="type-39fe5799e9e346-9da9de"></a> 对齐要求 `TensorEAlignmentM` 在此特化采用 `TensorEAtomM`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L126)

<a id="type-39fe5799e9e346-826197"></a> 对齐要求 `TensorEAlignmentK` 在此特化采用 `TensorEAtomK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L127)

<a id="type-39fe5799e9e346-c2dcf5"></a> 对齐要求 `TensorAAlignmentK` 在此特化采用 `conditional_t<GmmaMajorA == GMMA::Major::MN, LogicalElemsAPerChunk, Int<128 / sizeof_bits_v<ElementAMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L133)

<a id="type-39fe5799e9e346-3da5aa"></a> 对齐要求 `TensorAAlignmentM` 在此特化采用 `conditional_t<GmmaMajorA == GMMA::Major::MN, Int<128 / sizeof_bits_v<ElementAMmaRaw> * ElemsARawPerElementAMmaRaw{}>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L139)

<a id="type-e7b3d366e3b135"></a> **`Sm90GemmSparseConfig`**。

<a id="type-e7b3d366e3b135-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L65)

<a id="type-e7b3d366e3b135-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L66)

<a id="type-e7b3d366e3b135-dd376a"></a> 元素或操作数表示 `ElementEMmaRaw` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L70)

<a id="type-e7b3d366e3b135-62ad98"></a> `ElementEMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L71)

<a id="type-e7b3d366e3b135-b3fbcb"></a> 元素或操作数表示 `ElemsARawPerElementAMmaRaw` 在此特化采用 `_1`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L85)

<a id="type-e7b3d366e3b135-75dfab"></a> 元素或操作数表示 `ElementASparsity` 在此特化采用 `ElementAMmaSparsity`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L88)

<a id="type-e7b3d366e3b135-89aa71"></a> 元素或操作数表示 `ElementEBitsPerChunk` 在此特化采用 `_4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L96)

<a id="type-e7b3d366e3b135-81699b"></a> 元素或操作数表示 `ElementEBitsPerElementAMma` 在此特化采用 `conditional_t<IsTF32, _4, _2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L97)

<a id="type-e7b3d366e3b135-522a1c"></a> `BlockK` 的编译期表示在该实例绑定为 `Int<512 / sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L104)

<a id="type-e7b3d366e3b135-108ef0"></a> `TensorEAtomK` 的编译期表示在该实例绑定为 `Int<size<1>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L122)

<a id="type-e7b3d366e3b135-af7bad"></a> `TensorEAtomM` 的编译期表示在该实例绑定为 `Int<size<0>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L123)

<a id="type-e7b3d366e3b135-9da9de"></a> 对齐要求 `TensorEAlignmentM` 在此特化采用 `TensorEAtomM`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L126)

<a id="type-e7b3d366e3b135-826197"></a> 对齐要求 `TensorEAlignmentK` 在此特化采用 `TensorEAtomK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L127)

<a id="type-e7b3d366e3b135-c2dcf5"></a> 对齐要求 `TensorAAlignmentK` 在此特化采用 `conditional_t<GmmaMajorA == GMMA::Major::MN, LogicalElemsAPerChunk, Int<128 / sizeof_bits_v<ElementAMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L133)

<a id="type-e7b3d366e3b135-3da5aa"></a> 对齐要求 `TensorAAlignmentM` 在此特化采用 `conditional_t<GmmaMajorA == GMMA::Major::MN, Int<128 / sizeof_bits_v<ElementAMmaRaw> * ElemsARawPerElementAMmaRaw{}>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L139)

<a id="type-e721796d281c98"></a> **`Sm90GemmSparseConfig`**。

<a id="type-e721796d281c98-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L65)

<a id="type-e721796d281c98-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L66)

<a id="type-e721796d281c98-dd376a"></a> 元素或操作数表示 `ElementEMmaRaw` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L70)

<a id="type-e721796d281c98-62ad98"></a> `ElementEMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L71)

<a id="type-e721796d281c98-b3fbcb"></a> 元素或操作数表示 `ElemsARawPerElementAMmaRaw` 在此特化采用 `_1`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L85)

<a id="type-e721796d281c98-75dfab"></a> 元素或操作数表示 `ElementASparsity` 在此特化采用 `ElementAMmaSparsity`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L88)

<a id="type-e721796d281c98-89aa71"></a> 元素或操作数表示 `ElementEBitsPerChunk` 在此特化采用 `_4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L96)

<a id="type-e721796d281c98-81699b"></a> 元素或操作数表示 `ElementEBitsPerElementAMma` 在此特化采用 `conditional_t<IsTF32, _4, _2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L97)

<a id="type-e721796d281c98-522a1c"></a> `BlockK` 的编译期表示在该实例绑定为 `Int<512 / sizeof_bits_v<ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L104)

<a id="type-e721796d281c98-108ef0"></a> `TensorEAtomK` 的编译期表示在该实例绑定为 `Int<size<1>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L122)

<a id="type-e721796d281c98-af7bad"></a> `TensorEAtomM` 的编译期表示在该实例绑定为 `Int<size<0>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L123)

<a id="type-e721796d281c98-9da9de"></a> 对齐要求 `TensorEAlignmentM` 在此特化采用 `TensorEAtomM`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L126)

<a id="type-e721796d281c98-826197"></a> 对齐要求 `TensorEAlignmentK` 在此特化采用 `TensorEAtomK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L127)

<a id="type-e721796d281c98-c2dcf5"></a> 对齐要求 `TensorAAlignmentK` 在此特化采用 `conditional_t<GmmaMajorA == GMMA::Major::MN, LogicalElemsAPerChunk, Int<128 / sizeof_bits_v<ElementAMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L133)

<a id="type-e721796d281c98-3da5aa"></a> 对齐要求 `TensorAAlignmentM` 在此特化采用 `conditional_t<GmmaMajorA == GMMA::Major::MN, Int<128 / sizeof_bits_v<ElementAMmaRaw> * ElemsARawPerElementAMmaRaw{}>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L139)

<a id="type-315d17d5eef15e"></a> **`Sm90GemmSparseConfig::deduce_layoutA`**。

<a id="type-315d17d5eef15e-463079"></a> `LayoutMMajor` 的坐标映射在该实例绑定为 `Layout<Shape <int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<ElementASparsity, Stride<_1, int64_t>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L147)

<a id="type-315d17d5eef15e-a45a8f"></a> `LayoutKMajor` 的坐标映射在该实例绑定为 `Layout<Shape <int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<int64_t, Stride<_1, ElementASparsity>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L154)

<a id="type-6bea18add02667"></a> **`Sm90GemmSparseConfig::deduce_layoutA`**。

<a id="type-6bea18add02667-463079"></a> `LayoutMMajor` 的坐标映射在该实例绑定为 `Layout<Shape <int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<ElementASparsity, Stride<_1, int64_t>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L147)

<a id="type-6bea18add02667-a45a8f"></a> `LayoutKMajor` 的坐标映射在该实例绑定为 `Layout<Shape <int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<int64_t, Stride<_1, ElementASparsity>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L154)

<a id="type-a90e1e052b8cb9"></a> **`Sm90GemmSparseConfig::deduce_layoutA`**。

<a id="type-a90e1e052b8cb9-463079"></a> `LayoutMMajor` 的坐标映射在该实例绑定为 `Layout<Shape <int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<ElementASparsity, Stride<_1, int64_t>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L147)

<a id="type-a90e1e052b8cb9-a45a8f"></a> `LayoutKMajor` 的坐标映射在该实例绑定为 `Layout<Shape <int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<int64_t, Stride<_1, ElementASparsity>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_sparse_config.inl#L154)

<a id="type-edd38805108461"></a> **`SsdMainloopTmaWarpSpecialized`**。

<a id="type-edd38805108461-05fb02"></a> tile 几何 `TileShapeIntraBMM1` 在此特化采用 `decltype(make_shape(L, L, N))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L62)

<a id="type-edd38805108461-1a8777"></a> tile 几何 `TileShapeIntraBMM2` 在此特化采用 `decltype(make_shape(L, D, N))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L63)

<a id="type-edd38805108461-a06adc"></a> tile 几何 `TileShapeInterBMM1` 在此特化采用 `decltype(make_shape(N, D, L))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L64)

<a id="type-edd38805108461-53e681"></a> tile 几何 `TileShapeInterBMM2` 在此特化采用 `decltype(make_shape(L, D, N))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L65)

<a id="type-edd38805108461-b2821d"></a> 流水级 `Stages` 在此特化采用 `gemm::collective::StageCount<Stages_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L72)

<a id="type-edd38805108461-82e07e"></a> 矩阵乘加路径 `TiledMmaIntra1` 随 `CollectiveIntraMma1` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L106)

<a id="type-edd38805108461-fbb9d4"></a> 矩阵乘加路径 `TiledMmaIntra2` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveIntraMma2::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L107)

<a id="type-edd38805108461-399975"></a> 矩阵乘加路径 `TiledMmaInter1` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveInterMma1::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L108)

<a id="type-edd38805108461-fabfe7"></a> 矩阵乘加路径 `TiledMmaInter2` 随 `CollectiveInterMma2` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L109)

<a id="type-edd38805108461-26b3f2"></a> 共享内存映射 `SmemLayoutX` 随 `CollectiveIntraMma2` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L111)

<a id="type-edd38805108461-910c38"></a> 共享内存映射 `SmemLayoutC` 随 `CollectiveIntraMma1` 的关联类型 `SmemLayoutA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L112)

<a id="type-edd38805108461-8be2d8"></a> 共享内存映射 `SmemLayoutP_Ref` 随 `CollectiveInterMma2` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L116)

<a id="type-edd38805108461-cb3062"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(take<0,2>(SmemLayoutP_Ref{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L117)

<a id="type-edd38805108461-ae3175"></a> 主循环路径 `MainloopPipelineX` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L119)

<a id="type-edd38805108461-f9eab0"></a> 主循环路径 `MainloopPipelineB` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L120)

<a id="type-edd38805108461-c3b8a3"></a> 主循环路径 `MainloopPipelineC` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L121)

<a id="type-edd38805108461-ab9218"></a> 主循环路径 `MainloopPipelineDelta` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L122)

<a id="type-edd38805108461-70dc31"></a> 坐标到存储偏移的映射 `LayoutX` 在此特化采用 `decltype(make_layout(make_shape(D, L, int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, L, int32_t(0))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L140)

<a id="type-edd38805108461-64c15c"></a> 坐标到存储偏移的映射 `LayoutDelta` 在此特化采用 `decltype(make_layout(make_shape(L, int32_t(0), int32_t(0)), make_stride(_1{}, L, int32_t(0))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L143)

<a id="type-edd38805108461-ecee9d"></a> 全局搬运的 tile 映射 `GmemTiledCopyX` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L146)

<a id="type-edd38805108461-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L147)

<a id="type-edd38805108461-f085d1"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L148)

<a id="type-d46f6a2f6e4d79"></a> **`SsdMainloopTmaWarpSpecialized::load_b_c`**。条件 `条件分支 (lane_predicate)`。

<a id="type-d46f6a2f6e4d79-8ef4ed"></a> 同步对象 `BarrierTypeB` 随 `MainloopPipelineB` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L462)

<a id="type-d46f6a2f6e4d79-9994f9"></a> 同步对象 `BarrierTypeC` 随 `MainloopPipelineC` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L473)

<a id="type-7886e2d5e3a32d"></a> **`SsdMainloopTmaWarpSpecialized::load_delta`**。条件 `条件分支 (lane_predicate)`。

<a id="type-7886e2d5e3a32d-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L564)

<a id="type-6a32f1d846c4bd"></a> **`SsdMainloopTmaWarpSpecialized::load_x`**。条件 `条件分支 (lane_predicate)`。

<a id="type-6a32f1d846c4bd-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L340)

<a id="type-885e20bd977f91"></a> **`SsdMainloopTmaWarpSpecialized::pre_inter_1`**。

<a id="type-885e20bd977f91-70bd07"></a> 共享内存映射 `SmemLayoutB` 随 `CollectiveInterMma1` 的关联类型 `SmemLayoutA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_gemm_tma_warpspecialized.hpp#L809)

[返回SM90 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
