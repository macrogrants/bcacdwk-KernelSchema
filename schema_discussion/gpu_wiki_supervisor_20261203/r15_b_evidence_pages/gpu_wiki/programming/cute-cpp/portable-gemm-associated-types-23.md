# PORTABLE gemm · 构建器与关联类型（23）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-fac319ddd02bf1"></a> **`RegularTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-fac319ddd02bf1-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L72)

<a id="type-fac319ddd02bf1-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L79)

<a id="type-fac319ddd02bf1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L81)

<a id="type-39769c38ae772b"></a> **`RegularTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-39769c38ae772b-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L72)

<a id="type-39769c38ae772b-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L79)

<a id="type-39769c38ae772b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L81)

<a id="type-84451ff7b0a929"></a> **`RegularTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-84451ff7b0a929-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L293)

<a id="type-84451ff7b0a929-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L301)

<a id="type-580cddb5c06611"></a> **`RegularTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-580cddb5c06611-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L293)

<a id="type-580cddb5c06611-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L301)

<a id="type-ccf41d1238e48d"></a> **`RowMajor`**。

<a id="type-ccf41d1238e48d-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L76)

<a id="type-669920b8b1e7fe"></a> **`RowMajor`**。

<a id="type-669920b8b1e7fe-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L86)

<a id="type-91f5ee3713c91e"></a> **`RowMajorBlockLinear`**。

<a id="type-91f5ee3713c91e-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L1111)

<a id="type-a748e36a7b771c"></a> **`RowMajorBlockLinear`**。

<a id="type-a748e36a7b771c-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L1121)

<a id="type-bca73d90af8ac5"></a> **`RowMajorInterleaved`**。

<a id="type-bca73d90af8ac5-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L263)

<a id="type-0cc3eed47635ec"></a> **`RowMajorInterleaved`**。

<a id="type-0cc3eed47635ec-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L273)

<a id="type-50d575a838fb94"></a> **`RuntimeBlockwiseScaleConfig`**。

<a id="type-50d575a838fb94-44cb19"></a> `ShapeSFA` 的形状在该实例绑定为 `Shape<Shape<int32_t, int32_t>, Shape<int32_t, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L186)

<a id="type-50d575a838fb94-d2c577"></a> `ShapeSFB` 的形状在该实例绑定为 `Shape<Shape<int32_t, int32_t>, Shape<int32_t, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L187)

<a id="type-50d575a838fb94-9ee8dd"></a> 坐标步长 `StrideSFA` 在此特化采用 `conditional_t<majorSFA == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L189)

<a id="type-50d575a838fb94-3b7088"></a> 坐标步长 `StrideSFB` 在此特化采用 `conditional_t<majorSFB == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L193)

<a id="type-50d575a838fb94-bcfe11"></a> `LayoutSFA` 的坐标映射在该实例绑定为 `Layout<ShapeSFA, StrideSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L197)

<a id="type-50d575a838fb94-c3e324"></a> `LayoutSFB` 的坐标映射在该实例绑定为 `Layout<ShapeSFB, StrideSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L198)

<a id="type-50d575a838fb94-b78ef0"></a> 缩放表示 `Sm100BlockwiseScaleConfig` 在此特化采用 `Sm1xxBlockwiseScaleConfig<SFVecSizeM, SFVecSizeN, SFVecSizeK, majorSFA, majorSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L283)

<a id="type-50d575a838fb94-228188"></a> 缩放表示 `Sm120BlockwiseScaleConfig` 在此特化采用 `Sm1xxBlockwiseScaleConfig<SFVecSizeM, SFVecSizeN, SFVecSizeK, majorSFA, majorSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L286)

<a id="type-fd5038ebc6e865"></a> **`SafeFP4`**。

<a id="type-fd5038ebc6e865-37af39"></a> 回写路径 `EpilogueTag` 在此特化采用 `tensorrt_llm::cutlass_extensions::EpilogueTag_`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L213)

<a id="type-fd5038ebc6e865-948797"></a> cluster 的几何 `InputClusterShape` 在此特化采用 `\ Shape<Int<CGA_M_>, Int<CGA_N_>, Int<CGA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L214)

<a id="type-fd5038ebc6e865-ff866c"></a> 回写路径 `InputEpilogueSchedule` 在此特化采用 `EpilogueSchedule_`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L221)

<a id="type-55320e6480d488"></a> **`SafeFP4`**。条件 `条件分支 (!COMPILE_HOPPER_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 90 && ArchTag::kMinComputeCapability < 100)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 100 && \ ArchTag::kMinComputeCapability < 120)，前项的 else 分支，条件分支 (!COMPILE_BLACKWELL_SM120_TMA_GROUPED_GEMMS_ENABLED && \ ArchTag::kMinComputeCapability >= 120)，前项的 else 分支，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< \ ArchTag, MmaTileShape, ClusterShape, DYNAMIC_CGA, T>)`。

<a id="type-55320e6480d488-c6e4f8"></a> 元素或操作数表示 `ElementType` 在此特化采用 `typename TllmToCutlassTypeAdapter<T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L275)

<a id="type-55320e6480d488-4c90f1"></a> 元素或操作数表示 `ElementWeight` 在此特化采用 `CutlassWeightType`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L291)

<a id="type-55320e6480d488-5394fb"></a> 元素或操作数表示 `ElementFinalOutput` 在此特化采用 `typename TllmToCutlassTypeAdapter<OutputType>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L295)

<a id="type-55320e6480d488-0e25e1"></a> 元素或操作数表示 `ElementCSafe` 在此特化采用 `ElementD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L300)

<a id="type-55320e6480d488-df3f7c"></a> 元素或操作数表示 `ElementRouterScales` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L305)

<a id="type-55320e6480d488-72d4b3"></a> 元素或操作数表示 `ElementActBlockScaled` 在此特化采用 `\ std::conditional_t<IsSM120, \ std::conditional_t<IsMXFPX, mx_float8_t<ElementAct>, \ nv_float4_t<ElementAct>>, \ tuple<ElementAct, ElementSF>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L310)

<a id="type-55320e6480d488-613d97"></a> 回写路径 `EpilogueOp` 在此特化采用 `\ epilogue::fusion::LinearCombination<ElementD, ElementAccumulator, ElementC, \ ElementAccumulator>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L357)

<a id="type-55320e6480d488-c61482"></a> 回写路径 `EpilogueScheduleSM90` 在此特化采用 `epilogue::PtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L368)

<a id="type-55320e6480d488-a89bed"></a> 回写路径 `EpilogueScheduleSM120` 在此特化采用 `epilogue::TmaWarpSpecialized`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L376)

<a id="type-55320e6480d488-432bff"></a> 元素或操作数表示 `EpilogueElementC` 在此特化采用 `std::conditional_t<IsSM120, ElementCSafe, ElementC>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L380)

<a id="type-55320e6480d488-bf0c4a"></a> 回写路径 `EpilogueTensorOp` 在此特化采用 `std::conditional_t<IsBlackwell && IsBlockScaled, \ arch::OpClassBlockScaledTensorOp, \ arch::OpClassTensorOp>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L381)

<a id="type-55320e6480d488-aaa0d2"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `std::conditional_t<IsFinalizeFusion, CollectiveEpilogueFinalize, \ CollectiveEpilogueDefault>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L433)

<a id="type-55320e6480d488-02a034"></a> 流水级 `StageCountAutoCarveout` 在此特化采用 `\ gemm::collective::StageCountAutoCarveout<static_cast<int>( \ sizeof(typename CollectiveEpilogue::SharedStorage))>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L436)

<a id="type-55320e6480d488-ec1beb"></a> 任务分发或静态调度 `KernelScheduleSM90` 在此特化采用 `std::conditional_t< \ IsFP8, gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8FastAccum, \ gemm::KernelPtrArrayTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L440)

<a id="type-55320e6480d488-493c56"></a> 任务分发或静态调度 `KernelSchedule2SmSm100BlockScaled` 在此特化采用 `\ std::conditional_t<IsMXFPX, \ gemm::KernelPtrArrayTmaWarpSpecialized2SmMxf8f6f4Sm100, \ gemm::KernelPtrArrayTmaWarpSpecialized2SmNvf4Sm100>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L444)

<a id="type-55320e6480d488-1383df"></a> 任务分发或静态调度 `KernelSchedule1SmSm100BlockScaled` 在此特化采用 `\ std::conditional_t<IsMXFPX, \ gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf8f6f4Sm100, \ gemm::KernelPtrArrayTmaWarpSpecialized1SmNvf4Sm100>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L448)

<a id="type-55320e6480d488-48b85b"></a> 任务分发或静态调度 `KernelScheduleSM10x` 在此特化采用 `\ std::conditional_t<IsSM103, KernelScheduleSM103, KernelScheduleSM100>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L464)

<a id="type-55320e6480d488-6da7b8"></a> 任务分发或静态调度 `KernelScheduleSM120` 在此特化采用 `cutlass ::gemm ::collective::KernelScheduleAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L466)

<a id="type-55320e6480d488-b26bff"></a> 任务分发或静态调度 `KernelScheduleBW` 在此特化采用 `\ std::conditional_t<IsSM120, KernelScheduleSM120, KernelScheduleSM10x>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L467)

<a id="type-55320e6480d488-3b3fcb"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `\ std::conditional_t<IsBlackwell, KernelScheduleBW, KernelScheduleSM90>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L470)

<a id="type-55320e6480d488-315683"></a> 运算类型 `TensorOp` 在此特化采用 `std::conditional_t<IsBlackwell && IsBlockScaled, \ arch::OpClassBlockScaledTensorOp, \ arch::OpClassTensorOp>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L473)

<a id="type-55320e6480d488-ca0dea"></a> 元素或操作数表示 `MainloopElementAct` 在此特化采用 `\ std::conditional_t<IsBlackwell && IsBlockScaled, ElementActBlockScaled, ElementAct>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L477)

<a id="type-55320e6480d488-cfca86"></a> 元素或操作数表示 `MainloopElementWeight` 在此特化采用 `std::conditional_t<IsBlackwell && IsBlockScaled, \ ElementWeightBlockScaled, ElementWeight>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L479)

<a id="type-55320e6480d488-112e6a"></a> 元素或操作数表示 `SwappedMainloopElementA` 在此特化采用 `\ std::conditional_t<SwapAB, MainloopElementWeight, MainloopElementAct>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L481)

<a id="type-55320e6480d488-359ab6"></a> 元素或操作数表示 `SwappedMainloopElementB` 在此特化采用 `\ std::conditional_t<SwapAB, MainloopElementAct, MainloopElementWeight>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L483)

<a id="type-55320e6480d488-f69d7c"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `\ gemm::kernel::GemmUniversal<TmaWarpSpecializedGroupedGemmInput::ProblemShape, \ CollectiveMainloop, CollectiveEpilogue, void, \ void>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L500)

<a id="type-55320e6480d488-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L563)

<a id="type-55320e6480d488-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L614)

<a id="type-55320e6480d488-729bab"></a> 回写路径 `EpilogueScalars` 在此特化采用 `decltype(EpilogueArguments{}.thread)`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L615)

<a id="type-3a3de59d7d5789"></a> **`ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, Policy_, 32, PartitionsK_>::add_pointer_offset`**。

<a id="type-3a3de59d7d5789-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L112)

<a id="type-3a3de59d7d5789-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L127)

<a id="type-487c37d8e5fee1"></a> **`ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, Policy_, 32, PartitionsK_>::add_pointer_offset`**。

<a id="type-487c37d8e5fee1-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L112)

<a id="type-487c37d8e5fee1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L127)

<a id="type-1ab14c9948363e"></a> **`ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, Policy_, 32, PartitionsK_>::add_pointer_offset`**。

<a id="type-1ab14c9948363e-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L112)

<a id="type-1ab14c9948363e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L127)

<a id="type-6a1ccd362838fc"></a> **`ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, Policy_, 32, PartitionsK_>`**。

<a id="type-6a1ccd362838fc-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L379)

<a id="type-6a1ccd362838fc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L388)

<a id="type-2fa15d1c9372cb"></a> **`ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, Policy_, 32, PartitionsK_>`**。

<a id="type-2fa15d1c9372cb-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L379)

<a id="type-2fa15d1c9372cb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L388)

<a id="type-9dd9af88f25546"></a> **`ScaleBiasTileIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, Policy_, 32, PartitionsK_>`**。

<a id="type-9dd9af88f25546-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L379)

<a id="type-9dd9af88f25546-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/scale_bias_tile_iterator.h#L388)

<a id="type-7dca4e6288d0d6"></a> **`SelectBase`**。

<a id="type-7dca4e6288d0d6-80dfde"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `SelectBase<ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_universal.h#L262)

<a id="type-ff71e7a99d7499"></a> **`SelectBase`**。

<a id="type-ff71e7a99d7499-80dfde"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `SelectBase<ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_universal.h#L262)

<a id="type-14667a2e88ed75"></a> **`SelectBase`**。

<a id="type-14667a2e88ed75-80dfde"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `SelectBase<ThreadblockSwizzle>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_universal.h#L262)

<a id="type-4e944071299fff"></a> **`SharedStorage`**。

<a id="type-4e944071299fff-70644a"></a> 回写路径 `EpilogueStorage` 随 `EpilogueOutputOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_blockscaled.h#L229)

<a id="type-bacae6ca73e68e"></a> **`SharedStorage`**。

<a id="type-bacae6ca73e68e-70644a"></a> 回写路径 `EpilogueStorage` 随 `EpilogueOutputOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_blockscaled.h#L229)

<a id="type-e84dedda0bb1d2"></a> **`Sm1xxBlockwiseScaleConfig`**。

<a id="type-e84dedda0bb1d2-7a1fab"></a> `ShapeSFA` 的形状在该实例绑定为 `Shape<Shape<Int<SFVecSizeM>, int32_t>, Shape<Int<SFVecSizeK>, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L54)

<a id="type-e84dedda0bb1d2-d3d21d"></a> `ShapeSFB` 的形状在该实例绑定为 `Shape<Shape<Int<SFVecSizeN>, int32_t>, Shape<Int<SFVecSizeK>, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L55)

<a id="type-e84dedda0bb1d2-9ee8dd"></a> 坐标步长 `StrideSFA` 在此特化采用 `conditional_t<majorSFA == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L57)

<a id="type-e84dedda0bb1d2-3b7088"></a> 坐标步长 `StrideSFB` 在此特化采用 `conditional_t<majorSFB == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L61)

<a id="type-e84dedda0bb1d2-bcfe11"></a> `LayoutSFA` 的坐标映射在该实例绑定为 `Layout<ShapeSFA, StrideSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L65)

<a id="type-e84dedda0bb1d2-c3e324"></a> `LayoutSFB` 的坐标映射在该实例绑定为 `Layout<ShapeSFB, StrideSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/blockwise_scale_layout.hpp#L66)

<a id="type-aeb163557db4c9"></a> **`SoftmaxScaleBiasTransform`**。

<a id="type-aeb163557db4c9-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/softmax_scale_bias_transform.h#L80)

<a id="type-aeb163557db4c9-9936c3"></a> 运算类型 `NormSumOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/softmax_scale_bias_transform.h#L81)

<a id="type-617822b2c4e680"></a> **`SoftmaxScaleBiasTransform`**。

<a id="type-617822b2c4e680-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/softmax_scale_bias_transform.h#L80)

<a id="type-617822b2c4e680-9936c3"></a> 运算类型 `NormSumOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/softmax_scale_bias_transform.h#L81)

<a id="type-fefb4574cb4258"></a> **`SoftmaxScaleBiasTransform`**。

<a id="type-fefb4574cb4258-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/softmax_scale_bias_transform.h#L80)

<a id="type-fefb4574cb4258-9936c3"></a> 运算类型 `NormSumOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/softmax_scale_bias_transform.h#L81)

<a id="type-b392310e87080f"></a> **`SparseGemm`**。

<a id="type-b392310e87080f-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse.h#L228)

<a id="type-b392310e87080f-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse.h#L231)

<a id="type-b392310e87080f-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse.h#L234)

<a id="type-b392310e87080f-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse.h#L235)

<a id="type-1cc97f16a2277d"></a> **`SparseGemm`**。

<a id="type-1cc97f16a2277d-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse.h#L228)

<a id="type-1cc97f16a2277d-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse.h#L231)

<a id="type-1cc97f16a2277d-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse.h#L234)

<a id="type-1cc97f16a2277d-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse.h#L235)

<a id="type-0309fac410b168"></a> **`SparseGemm`**。

<a id="type-0309fac410b168-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse.h#L228)

<a id="type-0309fac410b168-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse.h#L231)

<a id="type-0309fac410b168-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse.h#L234)

<a id="type-0309fac410b168-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse.h#L235)

<a id="type-372b048d27dac0"></a> **`SparseGemm`**。

<a id="type-372b048d27dac0-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm.h#L79)

<a id="type-372b048d27dac0-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm.h#L81)

<a id="type-372b048d27dac0-f640e4"></a> 所引用的元素和地址布局 `TensorRefE` 随 `Mma::IteratorE` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm.h#L83)

<a id="type-5d767e0aae4c37"></a> **`SparseGemm`**。

<a id="type-5d767e0aae4c37-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sparse_gemm.h#L79)

<a id="type-5d767e0aae4c37-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sparse_gemm.h#L81)

<a id="type-5d767e0aae4c37-f640e4"></a> 所引用的元素和地址布局 `TensorRefE` 随 `Mma::IteratorE` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sparse_gemm.h#L83)

<a id="type-d5b35156ebcb0c"></a> **`SparseGemm`**。

<a id="type-d5b35156ebcb0c-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm.h#L79)

<a id="type-d5b35156ebcb0c-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm.h#L81)

<a id="type-d5b35156ebcb0c-f640e4"></a> 所引用的元素和地址布局 `TensorRefE` 随 `Mma::IteratorE` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm.h#L83)

<a id="type-f0f3840fd981ba"></a> **`SparseGemmUniversal3xOperation`**。

<a id="type-f0f3840fd981ba-724be1"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(typename CollectiveMainloop::LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/sparse_gemm_operation_3x.hpp#L102)

<a id="type-f0f3840fd981ba-74e561"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, typename Operator::ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/sparse_gemm_operation_3x.hpp#L108)

<a id="type-9003fe5d066986"></a> **`SparseGemmUniversal3xOperation`**。

<a id="type-9003fe5d066986-724be1"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(typename CollectiveMainloop::LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L102)

<a id="type-9003fe5d066986-74e561"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, typename Operator::ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/sparse_gemm_operation_3x.hpp#L108)

<a id="type-ae545a52a55064"></a> **`SparseGemmUniversal3xOperation`**。

<a id="type-ae545a52a55064-724be1"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(typename CollectiveMainloop::LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/sparse_gemm_operation_3x.hpp#L83)

<a id="type-ae545a52a55064-74e561"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutATag, SparseConfig, typename Operator::ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/sparse_gemm_operation_3x.hpp#L89)

<a id="type-9b1207281d6526"></a> **`SparseGemmWithAbsmax`**。

<a id="type-9b1207281d6526-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L83)

<a id="type-9b1207281d6526-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L85)

<a id="type-9b1207281d6526-f640e4"></a> 所引用的元素和地址布局 `TensorRefE` 随 `Mma::IteratorE` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L87)

<a id="type-9b1207281d6526-92ef03"></a> 所引用的元素和地址布局 `TensorRefC` 随 `Epilogue::OutputTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L90)

<a id="type-9b1207281d6526-eded80"></a> 所引用的元素和地址布局 `TensorRefD` 随 `Epilogue::OutputTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L92)

<a id="type-9b1207281d6526-671e3b"></a> 所引用的元素和地址布局 `TensorRefAux` 随 `Epilogue::AuxOutputTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L94)

<a id="type-8129d3ebd7c22f"></a> **`SparseGemmWithAbsmax`**。

<a id="type-8129d3ebd7c22f-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L119)

<a id="type-8129d3ebd7c22f-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L122)

<a id="type-8129d3ebd7c22f-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L125)

<a id="type-8129d3ebd7c22f-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L126)

<a id="type-8b88e8ed2c6cae"></a> **`SparseGemmWithAbsmax`**。

<a id="type-8b88e8ed2c6cae-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L83)

<a id="type-8b88e8ed2c6cae-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L85)

<a id="type-8b88e8ed2c6cae-f640e4"></a> 所引用的元素和地址布局 `TensorRefE` 随 `Mma::IteratorE` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L87)

<a id="type-8b88e8ed2c6cae-92ef03"></a> 所引用的元素和地址布局 `TensorRefC` 随 `Epilogue::OutputTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L90)

<a id="type-8b88e8ed2c6cae-eded80"></a> 所引用的元素和地址布局 `TensorRefD` 随 `Epilogue::OutputTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L92)

<a id="type-8b88e8ed2c6cae-671e3b"></a> 所引用的元素和地址布局 `TensorRefAux` 随 `Epilogue::AuxOutputTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_absmax.h#L94)

<a id="type-56101d190788ff"></a> **`SparseGemmWithAbsmax`**。

<a id="type-56101d190788ff-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L119)

<a id="type-56101d190788ff-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L122)

<a id="type-56101d190788ff-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L125)

<a id="type-56101d190788ff-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L126)

<a id="type-eda6fea06e708b"></a> **`SparseGemmWithEpilogueVisitor`**。

<a id="type-eda6fea06e708b-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_visitor.h#L68)

<a id="type-eda6fea06e708b-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_visitor.h#L70)

<a id="type-eda6fea06e708b-f640e4"></a> 所引用的元素和地址布局 `TensorRefE` 随 `Mma::IteratorE` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sparse_gemm_with_visitor.h#L72)

<a id="type-3909358d4f2338"></a> **`SparseGemmWithEpilogueVisitor`**。

<a id="type-3909358d4f2338-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_visitor.h#L68)

<a id="type-3909358d4f2338-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_visitor.h#L70)

<a id="type-3909358d4f2338-f640e4"></a> 所引用的元素和地址布局 `TensorRefE` 随 `Mma::IteratorE` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sparse_gemm_with_visitor.h#L72)

<a id="type-4ba3a55e8eb2dc"></a> **`SparseGemmWithVisitor`**。

<a id="type-4ba3a55e8eb2dc-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L120)

<a id="type-4ba3a55e8eb2dc-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L123)

<a id="type-f6e7901f111469"></a> **`SparseGemmWithVisitor`**。

<a id="type-f6e7901f111469-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L120)

<a id="type-f6e7901f111469-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L123)

<a id="type-12b17ef86bf4cc"></a> **`SparseMmaBase`**。

<a id="type-12b17ef86bf4cc-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L115)

<a id="type-12b17ef86bf4cc-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L138)

<a id="type-12b17ef86bf4cc-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L141)

<a id="type-12b17ef86bf4cc-40405c"></a> 张量引用将元素 `Operator::ElementE` 与实际布局 `Operator::LayoutE` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L144)

<a id="type-1c621af4187667"></a> **`SparseMmaBase`**。

<a id="type-1c621af4187667-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L115)

<a id="type-1c621af4187667-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L138)

<a id="type-1c621af4187667-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L141)

<a id="type-1c621af4187667-40405c"></a> 张量引用将元素 `Operator::ElementE` 与实际布局 `Operator::LayoutE` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L144)

<a id="type-4e5ad745078dfe"></a> **`SparseMmaBase`**。

<a id="type-4e5ad745078dfe-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L115)

<a id="type-4e5ad745078dfe-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L138)

<a id="type-4e5ad745078dfe-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L141)

<a id="type-4e5ad745078dfe-40405c"></a> 张量引用将元素 `Operator::ElementE` 与实际布局 `Operator::LayoutE` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L144)

<a id="type-d6e1fe4f6a21ca"></a> **`SparseMmaMultistage`**。

<a id="type-d6e1fe4f6a21ca-9e2775"></a> 元素或操作数表示 `ElementE` 随 `IteratorE` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L142)

<a id="type-d6e1fe4f6a21ca-bf0894"></a> 坐标到存储偏移的映射 `LayoutE` 随 `IteratorE` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L145)

<a id="type-3ed9d9d43e72ac"></a> **`SparseMmaMultistage`**。

<a id="type-3ed9d9d43e72ac-9e2775"></a> 元素或操作数表示 `ElementE` 随 `IteratorE` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L142)

<a id="type-3ed9d9d43e72ac-bf0894"></a> 坐标到存储偏移的映射 `LayoutE` 随 `IteratorE` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L145)

<a id="type-31d7b7127a7ea8"></a> **`SparseMmaMultistage`**。

<a id="type-31d7b7127a7ea8-9e2775"></a> 元素或操作数表示 `ElementE` 随 `IteratorE` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L142)

<a id="type-31d7b7127a7ea8-bf0894"></a> 坐标到存储偏移的映射 `LayoutE` 随 `IteratorE` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_multistage.h#L145)

<a id="type-65da97c2763206"></a> **`SparseMmaTensorOp`**。

<a id="type-65da97c2763206-95129a"></a> 元素或操作数表示 `ElementE` 在此特化采用 `typename platform::conditional<kMaxID2 == 1, uint32_t, uint16_t>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L163)

<a id="type-65da97c2763206-79ed30"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L175)

<a id="type-8db60bbe81fa74"></a> **`SparseMmaTensorOp`**。

<a id="type-8db60bbe81fa74-95129a"></a> 元素或操作数表示 `ElementE` 在此特化采用 `typename platform::conditional<kMaxID2 == 1, uint32_t, uint16_t>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L163)

<a id="type-8db60bbe81fa74-79ed30"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L175)

<a id="type-109e3afc01cbb4"></a> **`SparseMmaTensorOp`**。

<a id="type-109e3afc01cbb4-95129a"></a> 元素或操作数表示 `ElementE` 在此特化采用 `typename platform::conditional<kMaxID2 == 1, uint32_t, uint16_t>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L163)

<a id="type-109e3afc01cbb4-79ed30"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L175)

<a id="type-49e06e4c02c915"></a> **`SparseMmaTensorOp`**。

<a id="type-49e06e4c02c915-95129a"></a> 元素或操作数表示 `ElementE` 在此特化采用 `typename platform::conditional<kMaxID2 == 1, uint32_t, uint16_t>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L163)

<a id="type-49e06e4c02c915-79ed30"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L175)

<a id="type-cfeebf3febfb95"></a> **`SparseMmaTensorOp::operator()`**。

<a id="type-cfeebf3febfb95-67bd2b"></a> 矩阵乘加路径 `MmaOperandA` 随 `Policy::Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L250)

<a id="type-cfeebf3febfb95-4d2da9"></a> 矩阵乘加路径 `MmaOperandB` 随 `Policy::Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L251)

<a id="type-cfeebf3febfb95-3422c1"></a> 矩阵乘加路径 `MmaOperandC` 随 `Policy::Operator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L252)

<a id="type-cfeebf3febfb95-95b709"></a> 矩阵乘加路径 `MmaOperandE` 随 `Policy::Operator` 的关联类型 `FragmentE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L253)

<a id="type-b24acf8e82652a"></a> **`SparseMmaTensorOp::operator()`**。

<a id="type-b24acf8e82652a-67bd2b"></a> 矩阵乘加路径 `MmaOperandA` 随 `Policy::Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L250)

<a id="type-b24acf8e82652a-4d2da9"></a> 矩阵乘加路径 `MmaOperandB` 随 `Policy::Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L251)

<a id="type-b24acf8e82652a-3422c1"></a> 矩阵乘加路径 `MmaOperandC` 随 `Policy::Operator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L252)

<a id="type-b24acf8e82652a-95b709"></a> 矩阵乘加路径 `MmaOperandE` 随 `Policy::Operator` 的关联类型 `FragmentE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L253)

<a id="type-1a88ee29faa9a2"></a> **`SparseMmaTensorOp::operator()`**。

<a id="type-1a88ee29faa9a2-67bd2b"></a> 矩阵乘加路径 `MmaOperandA` 随 `Policy::Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L250)

<a id="type-1a88ee29faa9a2-4d2da9"></a> 矩阵乘加路径 `MmaOperandB` 随 `Policy::Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L251)

<a id="type-1a88ee29faa9a2-3422c1"></a> 矩阵乘加路径 `MmaOperandC` 随 `Policy::Operator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L252)

<a id="type-1a88ee29faa9a2-95b709"></a> 矩阵乘加路径 `MmaOperandE` 随 `Policy::Operator` 的关联类型 `FragmentE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L253)

<a id="type-3379f20b81793b"></a> **`SparseMmaTensorOp::operator()`**。

<a id="type-3379f20b81793b-67bd2b"></a> 矩阵乘加路径 `MmaOperandA` 随 `Policy::Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L250)

<a id="type-3379f20b81793b-4d2da9"></a> 矩阵乘加路径 `MmaOperandB` 随 `Policy::Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L251)

<a id="type-3379f20b81793b-3422c1"></a> 矩阵乘加路径 `MmaOperandC` 随 `Policy::Operator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L252)

<a id="type-3379f20b81793b-95b709"></a> 矩阵乘加路径 `MmaOperandE` 随 `Policy::Operator` 的关联类型 `FragmentE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_sparse_tensor_op.h#L253)

<a id="type-13e1e647e60a71"></a> **`SparseMmaTensorOpMetaTileIterator::Policy::add_pointer_offset`**。

<a id="type-13e1e647e60a71-104ad1"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kRow / kLdsmOpInner / LdsmShapeRow, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L149)

<a id="type-989f7745b8c41b"></a> **`SparseMmaTensorOpMetaTileIterator::Policy::add_pointer_offset`**。

<a id="type-989f7745b8c41b-104ad1"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kRow / kLdsmOpInner / LdsmShapeRow, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L149)

<a id="type-7ea3b9c6c0560c"></a> **`SparseMmaTensorOpMetaTileIterator::Policy::add_pointer_offset`**。

<a id="type-7ea3b9c6c0560c-104ad1"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kRow / kLdsmOpInner / LdsmShapeRow, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L149)

<a id="type-c98ee110e944e3"></a> **`SparseMmaTensorOpMetaTileIterator::add_pointer_offset`**。

<a id="type-c98ee110e944e3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L107)

<a id="type-de019eb494d458"></a> **`SparseMmaTensorOpMetaTileIterator::add_pointer_offset`**。

<a id="type-de019eb494d458-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L107)

<a id="type-9bb3ed9b23fbae"></a> **`SparseMmaTensorOpMetaTileIterator::add_pointer_offset`**。

<a id="type-9bb3ed9b23fbae-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L107)

<a id="type-2bdeeeb1fa8342"></a> **`SparseTestbed`**。

<a id="type-2bdeeeb1fa8342-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L156)

<a id="type-2bdeeeb1fa8342-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L157)

<a id="type-2bdeeeb1fa8342-a42603"></a> 线程到元素的映射 `ThreadMapE` 随 `MmaCore` 的关联类型 `IteratorThreadMapE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L158)

<a id="type-2bdeeeb1fa8342-ea9eff"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L174)

<a id="type-2bdeeeb1fa8342-bee327"></a> 坐标到存储偏移的映射 `ReorderedLayoutE` 随 `MmaCore` 的关联类型 `GmemLayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L175)

<a id="type-4ea0bde804ff3d"></a> **`SparseTestbed`**。

<a id="type-4ea0bde804ff3d-ea9eff"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L79)

<a id="type-4ea0bde804ff3d-d19ac6"></a> 坐标到存储偏移的映射 `ReorderedLayoutE` 随 `Gemm::GemmKernel` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_sparse.h#L80)

<a id="type-1383b9f4e23f28"></a> **`SparseTestbed`**。

<a id="type-1383b9f4e23f28-ea9eff"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L1301)

<a id="type-1383b9f4e23f28-178a7b"></a> 坐标到存储偏移的映射 `ReorderedLayoutE` 在此特化采用 `layout::ColumnMajorInterleaved<Interleaved>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/testbed.h#L1302)

<a id="type-4662c6c35f2403"></a> **`SparseTestbed`**。

<a id="type-4662c6c35f2403-ea9eff"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L79)

<a id="type-4662c6c35f2403-d19ac6"></a> 坐标到存储偏移的映射 `ReorderedLayoutE` 随 `Gemm::GemmKernel` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sparse.h#L80)

<a id="type-37481f6d6b2f4a"></a> **`SparseTestbed`**。

<a id="type-37481f6d6b2f4a-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L156)

<a id="type-37481f6d6b2f4a-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L157)

<a id="type-37481f6d6b2f4a-a42603"></a> 线程到元素的映射 `ThreadMapE` 随 `MmaCore` 的关联类型 `IteratorThreadMapE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L158)

<a id="type-37481f6d6b2f4a-ea9eff"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L174)

<a id="type-37481f6d6b2f4a-bee327"></a> 坐标到存储偏移的映射 `ReorderedLayoutE` 随 `MmaCore` 的关联类型 `GmemLayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L175)

<a id="type-dc6395139d6332"></a> **`SparseTestbed`**。

<a id="type-dc6395139d6332-ea9eff"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L1301)

<a id="type-dc6395139d6332-178a7b"></a> 坐标到存储偏移的映射 `ReorderedLayoutE` 在此特化采用 `layout::ColumnMajorInterleaved<Interleaved>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/testbed.h#L1302)

<a id="type-a562ba6e8e40be"></a> **`SparseTestbed`**。

<a id="type-a562ba6e8e40be-ea9eff"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L79)

<a id="type-a562ba6e8e40be-d19ac6"></a> 坐标到存储偏移的映射 `ReorderedLayoutE` 随 `Gemm::GemmKernel` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sparse.h#L80)

<a id="type-6d25c0adce39b1"></a> **`StrideToLayoutTagC`**。

<a id="type-6d25c0adce39b1-ff0efd"></a> 坐标到存储偏移的映射 `StrideToLayoutTagA_t` 在此特化采用 `typename StrideToLayoutTagA<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L288)

<a id="type-6d25c0adce39b1-366af1"></a> 坐标到存储偏移的映射 `StrideToLayoutTagB_t` 在此特化采用 `typename StrideToLayoutTagB<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L291)

<a id="type-6d25c0adce39b1-fa1a9a"></a> 坐标到存储偏移的映射 `StrideToLayoutTagC_t` 在此特化采用 `typename StrideToLayoutTagC<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L294)

<a id="type-3c8fa211125d68"></a> **`StrideToLayoutTagC`**。

<a id="type-3c8fa211125d68-ff0efd"></a> 坐标到存储偏移的映射 `StrideToLayoutTagA_t` 在此特化采用 `typename StrideToLayoutTagA<S>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/layout.hpp#L202)

<a id="type-3c8fa211125d68-366af1"></a> 坐标到存储偏移的映射 `StrideToLayoutTagB_t` 在此特化采用 `typename StrideToLayoutTagB<S>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/layout.hpp#L205)

<a id="type-3c8fa211125d68-fa1a9a"></a> 坐标到存储偏移的映射 `StrideToLayoutTagC_t` 在此特化采用 `typename StrideToLayoutTagC<S>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/detail/layout.hpp#L208)

<a id="type-5fe4a52012bbfa"></a> **`StrideToLayoutTagC`**。

<a id="type-5fe4a52012bbfa-ff0efd"></a> 坐标到存储偏移的映射 `StrideToLayoutTagA_t` 在此特化采用 `typename StrideToLayoutTagA<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L288)

<a id="type-5fe4a52012bbfa-366af1"></a> 坐标到存储偏移的映射 `StrideToLayoutTagB_t` 在此特化采用 `typename StrideToLayoutTagB<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L291)

<a id="type-5fe4a52012bbfa-fa1a9a"></a> 坐标到存储偏移的映射 `StrideToLayoutTagC_t` 在此特化采用 `typename StrideToLayoutTagC<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L294)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
