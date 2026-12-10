# PORTABLE gemm · 构建器与关联类型（13）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-c21387b8bd20ed"></a> **`GenericBarrier`**。

<a id="type-c21387b8bd20ed-f6441d"></a> 同步对象 `Barrier` 在此特化采用 `GenericBarrier<detail::SyncthreadsSync>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L213)

<a id="type-1d424029cb1368"></a> **`GenericBarrier`**。

<a id="type-1d424029cb1368-f6441d"></a> 同步对象 `Barrier` 在此特化采用 `GenericBarrier<detail::SyncthreadsSync>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L213)

<a id="type-b6763953e74f1b"></a> **`GettEpilogueParams`**。

<a id="type-b6763953e74f1b-094521"></a> 坐标到存储偏移的映射 `LayoutSfD` 随 `TensorSFD` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L214)

<a id="type-99f83eeb2b909b"></a> **`GettEpilogueParams`**。

<a id="type-99f83eeb2b909b-094521"></a> 坐标到存储偏移的映射 `LayoutSfD` 随 `TensorSFD` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L214)

<a id="type-31c42a72977356"></a> **`GettMainloopParams`**。

<a id="type-31c42a72977356-17cb02"></a> 坐标到存储偏移的映射 `LayoutSfA` 随 `TensorSfA` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L97)

<a id="type-31c42a72977356-596758"></a> 坐标到存储偏移的映射 `LayoutSfB` 随 `TensorSfB` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L99)

<a id="type-96d3b5bb6e263e"></a> **`GettMainloopParams`**。

<a id="type-96d3b5bb6e263e-17cb02"></a> 坐标到存储偏移的映射 `LayoutSfA` 随 `TensorSfA` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L97)

<a id="type-96d3b5bb6e263e-596758"></a> 坐标到存储偏移的映射 `LayoutSfB` 随 `TensorSfB` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L99)

<a id="type-809bf474f65a1f"></a> **`GroupGEMMBlockWiseFp8Config`**。

<a id="type-809bf474f65a1f-aa1cdb"></a> 坐标到存储偏移的映射 `SLayoutXAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleX, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L125)

<a id="type-809bf474f65a1f-05b4db"></a> 坐标到存储偏移的映射 `SLayoutWAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleW, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L126)

<a id="type-809bf474f65a1f-93f0a2"></a> 坐标到存储偏移的映射 `SLayoutYAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleY, Tout, false>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L127)

<a id="type-809bf474f65a1f-6b69f1"></a> 坐标到存储偏移的映射 `SLayoutX` 在此特化采用 `decltype(tile_to_shape(SLayoutXAtom{}, make_shape(Int<kTileM>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L129)

<a id="type-809bf474f65a1f-e8b301"></a> 坐标到存储偏移的映射 `SLayoutW` 在此特化采用 `decltype(tile_to_shape(SLayoutWAtom{}, make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L131)

<a id="type-809bf474f65a1f-28409e"></a> 坐标到存储偏移的映射 `SLayoutY` 在此特化采用 `decltype(tile_to_shape(SLayoutYAtom{}, make_shape(Int<kTileN>{}, Int<kTileM>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L133)

<a id="type-809bf474f65a1f-ffa5dc"></a> 坐标到存储偏移的映射 `SLayoutXS` 在此特化采用 `decltype(make_layout(make_shape(Int<kStage>{}, Int<kTileS>{}), make_stride(Int<kTileS>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L135)

<a id="type-809bf474f65a1f-d0aa8d"></a> 坐标到存储偏移的映射 `SLayoutWS` 在此特化采用 `decltype(make_layout(make_shape(Int<kStage>{}, Int<kTileS>{}), make_stride(Int<kTileS>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L137)

<a id="type-809bf474f65a1f-4321eb"></a> 坐标到存储偏移的映射 `WarpgroupLayout` 在此特化采用 `decltype(make_layout(make_shape(Int<kWarpgroupM>{}, Int<kWarpgroupN>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L156)

<a id="type-809bf474f65a1f-4fe5cd"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(mma_selector<kTileM>(), WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L158)

<a id="type-1fcde554f09a4d"></a> **`GroupGEMMFp8Config`**。

<a id="type-1fcde554f09a4d-aa1cdb"></a> 坐标到存储偏移的映射 `SLayoutXAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleX, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L77)

<a id="type-1fcde554f09a4d-05b4db"></a> 坐标到存储偏移的映射 `SLayoutWAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleW, Tin>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L78)

<a id="type-1fcde554f09a4d-93f0a2"></a> 坐标到存储偏移的映射 `SLayoutYAtom` 在此特化采用 `decltype(slayout_selector<kSwizzleY, Tout, false>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L79)

<a id="type-1fcde554f09a4d-6b69f1"></a> 坐标到存储偏移的映射 `SLayoutX` 在此特化采用 `decltype(tile_to_shape(SLayoutXAtom{}, make_shape(Int<kTileM>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L81)

<a id="type-1fcde554f09a4d-e8b301"></a> 坐标到存储偏移的映射 `SLayoutW` 在此特化采用 `decltype(tile_to_shape(SLayoutWAtom{}, make_shape(Int<kTileN>{}, Int<kTileK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L83)

<a id="type-1fcde554f09a4d-28409e"></a> 坐标到存储偏移的映射 `SLayoutY` 在此特化采用 `decltype(tile_to_shape(SLayoutYAtom{}, make_shape(Int<kTileN>{}, Int<kTileM>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L85)

<a id="type-1fcde554f09a4d-4321eb"></a> 坐标到存储偏移的映射 `WarpgroupLayout` 在此特化采用 `decltype(make_layout(make_shape(Int<kWarpgroupM>{}, Int<kWarpgroupN>{}, Int<1>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L98)

<a id="type-1fcde554f09a4d-4fe5cd"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(mma_selector<kTileM>(), WarpgroupLayout{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/config.h#L100)

<a id="type-d24ffa254d48fc"></a> **`GroupProblemShape`**。

<a id="type-d24ffa254d48fc-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/group_array_problem_shape.hpp#L55)

<a id="type-48ea145dac2cc9"></a> **`GroupProblemShape`**。

<a id="type-48ea145dac2cc9-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/group_array_problem_shape.hpp#L55)

<a id="type-f2505789a3a5dc"></a> **`GroupProblemShape`**。

<a id="type-f2505789a3a5dc-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/group_array_problem_shape.hpp#L56)

<a id="type-7831064e10fced"></a> **`GroupProblemShape`**。

<a id="type-7831064e10fced-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/group_array_problem_shape.hpp#L56)

<a id="type-0a1e83cdbe4d8e"></a> **`GroupedBlockScaledGemmUniversal3xOperation`**。

<a id="type-0a1e83cdbe4d8e-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L472)

<a id="type-0a1e83cdbe4d8e-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L473)

<a id="type-0a1e83cdbe4d8e-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L481)

<a id="type-0a1e83cdbe4d8e-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L482)

<a id="type-e17b9f4c49ab9c"></a> **`GroupedBlockScaledGemmUniversal3xOperation`**。

<a id="type-e17b9f4c49ab9c-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L472)

<a id="type-e17b9f4c49ab9c-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L473)

<a id="type-e17b9f4c49ab9c-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L481)

<a id="type-e17b9f4c49ab9c-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L482)

<a id="type-22d301c8e5e683"></a> **`GroupedBlockScaledGemmUniversal3xOperation`**。

<a id="type-22d301c8e5e683-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L472)

<a id="type-22d301c8e5e683-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L473)

<a id="type-22d301c8e5e683-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L481)

<a id="type-22d301c8e5e683-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L482)

<a id="type-ec55db132b8ce7"></a> **`GroupedBlockScaledGemmUniversal3xOperation`**。

<a id="type-ec55db132b8ce7-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/grouped_gemm_operation_3x.hpp#L362)

<a id="type-ec55db132b8ce7-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/grouped_gemm_operation_3x.hpp#L363)

<a id="type-ec55db132b8ce7-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/grouped_gemm_operation_3x.hpp#L371)

<a id="type-ec55db132b8ce7-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/grouped_gemm_operation_3x.hpp#L372)

<a id="type-724f52c57f25b4"></a> **`GroupedBlockScaledGemmUniversal3xOperation`**。

<a id="type-724f52c57f25b4-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L472)

<a id="type-724f52c57f25b4-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L473)

<a id="type-724f52c57f25b4-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L481)

<a id="type-724f52c57f25b4-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L482)

<a id="type-1569dfb1275f0c"></a> **`GroupedBlockwiseGemmUniversal3xOperation`**。

<a id="type-1569dfb1275f0c-ad8517"></a> 元素或操作数表示 `ElementSFA` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L685)

<a id="type-1569dfb1275f0c-9eac63"></a> 元素或操作数表示 `ElementSFB` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L686)

<a id="type-1ce259771f8987"></a> **`GroupedBlockwiseGemmUniversal3xOperation`**。

<a id="type-1ce259771f8987-ad8517"></a> 元素或操作数表示 `ElementSFA` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L685)

<a id="type-1ce259771f8987-9eac63"></a> 元素或操作数表示 `ElementSFB` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/grouped_gemm_operation_3x.hpp#L686)

<a id="type-7ddeb152a475a1"></a> **`GroupedBlockwiseGemmUniversal3xOperation`**。

<a id="type-7ddeb152a475a1-ad8517"></a> 元素或操作数表示 `ElementSFA` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L685)

<a id="type-7ddeb152a475a1-9eac63"></a> 元素或操作数表示 `ElementSFB` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L686)

<a id="type-1b4ba90a821bc2"></a> **`GroupedBlockwiseGemmUniversal3xOperation`**。

<a id="type-1b4ba90a821bc2-ad8517"></a> 元素或操作数表示 `ElementSFA` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L685)

<a id="type-1b4ba90a821bc2-9eac63"></a> 元素或操作数表示 `ElementSFB` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L686)

<a id="type-e4e115e1adc755"></a> **`GroupedKernel`**。

<a id="type-e4e115e1adc755-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/grouped.h#L71)

<a id="type-e4e115e1adc755-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/grouped.h#L77)

<a id="type-e4e115e1adc755-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/grouped.h#L83)

<a id="type-e4e115e1adc755-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/grouped.h#L84)

<a id="type-e4e115e1adc755-5584d8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `BaseKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/grouped.h#L93)

<a id="type-ea8f4dfc34c6b8"></a> **`HostAuxLoad`**。

<a id="type-ea8f4dfc34c6b8-febf59"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<LayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L362)

<a id="type-61555139d2165e"></a> **`HostAuxLoad`**。

<a id="type-61555139d2165e-febf59"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<LayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L362)

<a id="type-e21c54751cd063"></a> **`HostAuxLoad`**。

<a id="type-e21c54751cd063-febf59"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<LayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L362)

<a id="type-fbfc01e62e9942"></a> **`HostAuxStore`**。

<a id="type-fbfc01e62e9942-febf59"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<LayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L517)

<a id="type-da1b3b0c1c8fc7"></a> **`HostAuxStore`**。

<a id="type-da1b3b0c1c8fc7-febf59"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<LayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L517)

<a id="type-05be98a4395b13"></a> **`HostAuxStore`**。

<a id="type-05be98a4395b13-febf59"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<LayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L517)

<a id="type-1e396ca0b51a37"></a> **`HostColBroadcast`**。

<a id="type-1e396ca0b51a37-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L292)

<a id="type-dceb89b66ec27e"></a> **`HostColBroadcast`**。

<a id="type-dceb89b66ec27e-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L292)

<a id="type-3d1a92ccc4ecaa"></a> **`HostColBroadcast`**。

<a id="type-3d1a92ccc4ecaa-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L292)

<a id="type-4b1bf0d0bb57a9"></a> **`HostCollectiveDefaultEpilogue`**。

<a id="type-4b1bf0d0bb57a9-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1615)

<a id="type-4b1bf0d0bb57a9-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1633)

<a id="type-4b1bf0d0bb57a9-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1634)

<a id="type-4b1bf0d0bb57a9-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1635)

<a id="type-4b1bf0d0bb57a9-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1636)

<a id="type-4b1bf0d0bb57a9-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1639)

<a id="type-4b1bf0d0bb57a9-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1640)

<a id="type-4b1bf0d0bb57a9-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1642)

<a id="type-e28e3f5b55446e"></a> **`HostCollectiveDefaultEpilogue`**。

<a id="type-e28e3f5b55446e-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L869)

<a id="type-e28e3f5b55446e-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L891)

<a id="type-e28e3f5b55446e-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L892)

<a id="type-e28e3f5b55446e-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L893)

<a id="type-e28e3f5b55446e-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L894)

<a id="type-e28e3f5b55446e-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L897)

<a id="type-e28e3f5b55446e-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L898)

<a id="type-e28e3f5b55446e-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L900)

<a id="type-65a303731c5646"></a> **`HostCollectiveDefaultEpilogue`**。

<a id="type-65a303731c5646-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L799)

<a id="type-65a303731c5646-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L821)

<a id="type-65a303731c5646-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L822)

<a id="type-65a303731c5646-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L823)

<a id="type-65a303731c5646-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L824)

<a id="type-65a303731c5646-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L827)

<a id="type-65a303731c5646-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L828)

<a id="type-65a303731c5646-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L830)

<a id="type-788c4ea6ddbb4c"></a> **`HostCollectiveDefaultEpilogue`**。

<a id="type-788c4ea6ddbb4c-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1615)

<a id="type-788c4ea6ddbb4c-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1633)

<a id="type-788c4ea6ddbb4c-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1634)

<a id="type-788c4ea6ddbb4c-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1635)

<a id="type-788c4ea6ddbb4c-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1636)

<a id="type-788c4ea6ddbb4c-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1639)

<a id="type-788c4ea6ddbb4c-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1640)

<a id="type-788c4ea6ddbb4c-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1642)

<a id="type-3c60b2b71d7a9b"></a> **`HostCollectiveDefaultEpilogue`**。

<a id="type-3c60b2b71d7a9b-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1615)

<a id="type-3c60b2b71d7a9b-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1633)

<a id="type-3c60b2b71d7a9b-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1634)

<a id="type-3c60b2b71d7a9b-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1635)

<a id="type-3c60b2b71d7a9b-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1636)

<a id="type-3c60b2b71d7a9b-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1639)

<a id="type-3c60b2b71d7a9b-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1640)

<a id="type-3c60b2b71d7a9b-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1642)

<a id="type-abc5b01def97b5"></a> **`HostCollectiveDefaultEpilogue`**。

<a id="type-abc5b01def97b5-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L869)

<a id="type-abc5b01def97b5-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L891)

<a id="type-abc5b01def97b5-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L892)

<a id="type-abc5b01def97b5-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L893)

<a id="type-abc5b01def97b5-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L894)

<a id="type-abc5b01def97b5-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L897)

<a id="type-abc5b01def97b5-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L898)

<a id="type-abc5b01def97b5-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L900)

<a id="type-c5820a1f6f2b7b"></a> **`HostCollectiveDefaultEpilogue`**。

<a id="type-c5820a1f6f2b7b-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L869)

<a id="type-c5820a1f6f2b7b-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L891)

<a id="type-c5820a1f6f2b7b-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L892)

<a id="type-c5820a1f6f2b7b-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L893)

<a id="type-c5820a1f6f2b7b-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L894)

<a id="type-c5820a1f6f2b7b-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L897)

<a id="type-c5820a1f6f2b7b-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L898)

<a id="type-c5820a1f6f2b7b-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L900)

<a id="type-f443c99f58e20f"></a> **`HostCollectiveDefaultEpilogue`**。

<a id="type-f443c99f58e20f-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1110)

<a id="type-f443c99f58e20f-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1128)

<a id="type-f443c99f58e20f-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1129)

<a id="type-f443c99f58e20f-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1130)

<a id="type-f443c99f58e20f-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1131)

<a id="type-f443c99f58e20f-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1134)

<a id="type-f443c99f58e20f-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1135)

<a id="type-f443c99f58e20f-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1137)

<a id="type-1dc978b8a876f6"></a> **`HostCollectiveEpilogue`**。

<a id="type-1dc978b8a876f6-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1855)

<a id="type-1dc978b8a876f6-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1872)

<a id="type-1dc978b8a876f6-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1873)

<a id="type-1dc978b8a876f6-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1874)

<a id="type-1dc978b8a876f6-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1875)

<a id="type-1dc978b8a876f6-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1878)

<a id="type-1dc978b8a876f6-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1879)

<a id="type-1dc978b8a876f6-c2675b"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `non_void_t<typename FusionOp::ElementBlockScaleFactor, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1900)

<a id="type-1dc978b8a876f6-42249a"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFD_VectorSize, IsKMajorSFD ? UMMA::Major::K : UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1901)

<a id="type-1dc978b8a876f6-9dfe35"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `non_void_t<typename FusionOp::ElementAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1912)

<a id="type-1dc978b8a876f6-a07a84"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `non_void_t<typename FusionOp::ElementAmax>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1913)

<a id="type-1dc978b8a876f6-a64e15"></a> 坐标到存储偏移的映射 `LayoutTagAux` 在此特化采用 `non_void_t<typename FusionOp::GmemLayoutTagAux, LayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1914)

<a id="type-aa879b68c3cd65"></a> **`HostCollectiveEpilogue`**。

<a id="type-aa879b68c3cd65-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1132)

<a id="type-aa879b68c3cd65-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1153)

<a id="type-aa879b68c3cd65-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1154)

<a id="type-aa879b68c3cd65-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1155)

<a id="type-aa879b68c3cd65-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1156)

<a id="type-aa879b68c3cd65-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1159)

<a id="type-aa879b68c3cd65-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1160)

<a id="type-aa879b68c3cd65-dddfe0"></a> 回写路径 `EpiloguePolicy` 随 `Epilogue` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1165)

<a id="type-aa879b68c3cd65-b9d2c5"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `non_void_t<remove_pointer_t<typename FusionOp::ElementBlockScaleFactor>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1182)

<a id="type-aa879b68c3cd65-f69b34"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig< SFD_VectorSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1183)

<a id="type-aa879b68c3cd65-9dfe35"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `non_void_t<typename FusionOp::ElementAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1196)

<a id="type-aa879b68c3cd65-a07a84"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `non_void_t<typename FusionOp::ElementAmax>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1197)

<a id="type-aa879b68c3cd65-a64e15"></a> 坐标到存储偏移的映射 `LayoutTagAux` 在此特化采用 `non_void_t<typename FusionOp::GmemLayoutTagAux, LayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1198)

<a id="type-da5fc4900ead30"></a> **`HostCollectiveEpilogue`**。

<a id="type-da5fc4900ead30-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1062)

<a id="type-da5fc4900ead30-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1083)

<a id="type-da5fc4900ead30-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1084)

<a id="type-da5fc4900ead30-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1085)

<a id="type-da5fc4900ead30-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1086)

<a id="type-da5fc4900ead30-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1089)

<a id="type-da5fc4900ead30-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1090)

<a id="type-da5fc4900ead30-dddfe0"></a> 回写路径 `EpiloguePolicy` 随 `Epilogue` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1095)

<a id="type-da5fc4900ead30-b9d2c5"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `non_void_t<remove_pointer_t<typename FusionOp::ElementBlockScaleFactor>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1112)

<a id="type-da5fc4900ead30-c0c4a0"></a> 缩放表示 `Sm100BlockScaledOutputConfig` 在此特化采用 `detail::Sm100BlockScaledOutputConfig< SFD_VectorSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1113)

<a id="type-da5fc4900ead30-9dfe35"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `non_void_t<typename FusionOp::ElementAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1126)

<a id="type-da5fc4900ead30-a07a84"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `non_void_t<typename FusionOp::ElementAmax>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1127)

<a id="type-da5fc4900ead30-a64e15"></a> 坐标到存储偏移的映射 `LayoutTagAux` 在此特化采用 `non_void_t<typename FusionOp::GmemLayoutTagAux, LayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1128)

<a id="type-0d7f2fe922f7cf"></a> **`HostCollectiveEpilogue`**。

<a id="type-0d7f2fe922f7cf-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1855)

<a id="type-0d7f2fe922f7cf-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1872)

<a id="type-0d7f2fe922f7cf-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1873)

<a id="type-0d7f2fe922f7cf-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1874)

<a id="type-0d7f2fe922f7cf-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1875)

<a id="type-0d7f2fe922f7cf-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1878)

<a id="type-0d7f2fe922f7cf-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1879)

<a id="type-0d7f2fe922f7cf-c2675b"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `non_void_t<typename FusionOp::ElementBlockScaleFactor, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1900)

<a id="type-0d7f2fe922f7cf-42249a"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFD_VectorSize, IsKMajorSFD ? UMMA::Major::K : UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1901)

<a id="type-0d7f2fe922f7cf-9dfe35"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `non_void_t<typename FusionOp::ElementAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1912)

<a id="type-0d7f2fe922f7cf-a07a84"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `non_void_t<typename FusionOp::ElementAmax>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1913)

<a id="type-0d7f2fe922f7cf-a64e15"></a> 坐标到存储偏移的映射 `LayoutTagAux` 在此特化采用 `non_void_t<typename FusionOp::GmemLayoutTagAux, LayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1914)

<a id="type-352f0fd76afe88"></a> **`HostCollectiveEpilogue`**。

<a id="type-352f0fd76afe88-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1855)

<a id="type-352f0fd76afe88-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1872)

<a id="type-352f0fd76afe88-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1873)

<a id="type-352f0fd76afe88-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1874)

<a id="type-352f0fd76afe88-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1875)

<a id="type-352f0fd76afe88-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1878)

<a id="type-352f0fd76afe88-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1879)

<a id="type-352f0fd76afe88-c2675b"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `non_void_t<typename FusionOp::ElementBlockScaleFactor, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1900)

<a id="type-352f0fd76afe88-42249a"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFD_VectorSize, IsKMajorSFD ? UMMA::Major::K : UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1901)

<a id="type-352f0fd76afe88-9dfe35"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `non_void_t<typename FusionOp::ElementAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1912)

<a id="type-352f0fd76afe88-a07a84"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `non_void_t<typename FusionOp::ElementAmax>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1913)

<a id="type-352f0fd76afe88-a64e15"></a> 坐标到存储偏移的映射 `LayoutTagAux` 在此特化采用 `non_void_t<typename FusionOp::GmemLayoutTagAux, LayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1914)

<a id="type-6924cfffbb5813"></a> **`HostCollectiveEpilogue`**。

<a id="type-6924cfffbb5813-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1132)

<a id="type-6924cfffbb5813-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1153)

<a id="type-6924cfffbb5813-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1154)

<a id="type-6924cfffbb5813-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1155)

<a id="type-6924cfffbb5813-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1156)

<a id="type-6924cfffbb5813-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1159)

<a id="type-6924cfffbb5813-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1160)

<a id="type-6924cfffbb5813-dddfe0"></a> 回写路径 `EpiloguePolicy` 随 `Epilogue` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1165)

<a id="type-6924cfffbb5813-b9d2c5"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `non_void_t<remove_pointer_t<typename FusionOp::ElementBlockScaleFactor>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1182)

<a id="type-6924cfffbb5813-f69b34"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig< SFD_VectorSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1183)

<a id="type-6924cfffbb5813-9dfe35"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `non_void_t<typename FusionOp::ElementAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1196)

<a id="type-6924cfffbb5813-a07a84"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `non_void_t<typename FusionOp::ElementAmax>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1197)

<a id="type-6924cfffbb5813-a64e15"></a> 坐标到存储偏移的映射 `LayoutTagAux` 在此特化采用 `non_void_t<typename FusionOp::GmemLayoutTagAux, LayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1198)

<a id="type-d2ca26c7a2fe68"></a> **`HostCollectiveEpilogue`**。

<a id="type-d2ca26c7a2fe68-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1132)

<a id="type-d2ca26c7a2fe68-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1153)

<a id="type-d2ca26c7a2fe68-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1154)

<a id="type-d2ca26c7a2fe68-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1155)

<a id="type-d2ca26c7a2fe68-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1156)

<a id="type-d2ca26c7a2fe68-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1159)

<a id="type-d2ca26c7a2fe68-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1160)

<a id="type-d2ca26c7a2fe68-dddfe0"></a> 回写路径 `EpiloguePolicy` 随 `Epilogue` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1165)

<a id="type-d2ca26c7a2fe68-b9d2c5"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `non_void_t<remove_pointer_t<typename FusionOp::ElementBlockScaleFactor>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1182)

<a id="type-d2ca26c7a2fe68-f69b34"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig< SFD_VectorSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1183)

<a id="type-d2ca26c7a2fe68-9dfe35"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `non_void_t<typename FusionOp::ElementAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1196)

<a id="type-d2ca26c7a2fe68-a07a84"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `non_void_t<typename FusionOp::ElementAmax>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1197)

<a id="type-d2ca26c7a2fe68-a64e15"></a> 坐标到存储偏移的映射 `LayoutTagAux` 在此特化采用 `non_void_t<typename FusionOp::GmemLayoutTagAux, LayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1198)

<a id="type-1ff01b2f54bb05"></a> **`HostCollectiveEpilogue`**。

<a id="type-1ff01b2f54bb05-493beb"></a> 回写路径 `Epilogue` 随 `kernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1350)

<a id="type-1ff01b2f54bb05-c16cb7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1367)

<a id="type-1ff01b2f54bb05-5f3e76"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1368)

<a id="type-1ff01b2f54bb05-70654d"></a> 坐标到存储偏移的映射 `LayoutTagScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1369)

<a id="type-1ff01b2f54bb05-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1370)

<a id="type-1ff01b2f54bb05-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1373)

<a id="type-1ff01b2f54bb05-7427a7"></a> 问题形状类型 `ProblemShapeType` 随 `kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1374)

<a id="type-1ff01b2f54bb05-c2675b"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `non_void_t<typename FusionOp::ElementBlockScaleFactor, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1394)

<a id="type-1ff01b2f54bb05-c0c4a0"></a> 缩放表示 `Sm100BlockScaledOutputConfig` 在此特化采用 `detail::Sm100BlockScaledOutputConfig< SFD_VectorSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1395)

<a id="type-1ff01b2f54bb05-9dfe35"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `non_void_t<typename FusionOp::ElementAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1407)

<a id="type-1ff01b2f54bb05-a07a84"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `non_void_t<typename FusionOp::ElementAmax>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1408)

<a id="type-1ff01b2f54bb05-a64e15"></a> 坐标到存储偏移的映射 `LayoutTagAux` 在此特化采用 `non_void_t<typename FusionOp::GmemLayoutTagAux, LayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1409)

<a id="type-6a127f29b6c96b"></a> **`HostCollectiveMainloop`**。

<a id="type-6a127f29b6c96b-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L363)

<a id="type-6a127f29b6c96b-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L364)

<a id="type-6a127f29b6c96b-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L367)

<a id="type-6a127f29b6c96b-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L368)

<a id="type-6a127f29b6c96b-ac04f4"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1280)

<a id="type-6a127f29b6c96b-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1283)

<a id="type-6a127f29b6c96b-8fb880"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1289)

<a id="type-6a127f29b6c96b-35c9aa"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutTagA, SparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1304)

<a id="type-31f082d9279a3a"></a> **`HostCollectiveMainloop`**。

<a id="type-31f082d9279a3a-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L302)

<a id="type-31f082d9279a3a-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L303)

<a id="type-31f082d9279a3a-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L308)

<a id="type-31f082d9279a3a-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L309)

<a id="type-aca36d2d8278aa"></a> **`HostCollectiveMainloop`**。

<a id="type-aca36d2d8278aa-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L308)

<a id="type-aca36d2d8278aa-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L309)

<a id="type-aca36d2d8278aa-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L314)

<a id="type-aca36d2d8278aa-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L315)

<a id="type-69bf3f40abee7a"></a> **`HostCollectiveMainloop`**。

<a id="type-69bf3f40abee7a-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L363)

<a id="type-69bf3f40abee7a-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L364)

<a id="type-69bf3f40abee7a-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L367)

<a id="type-69bf3f40abee7a-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L368)

<a id="type-69bf3f40abee7a-ac04f4"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1280)

<a id="type-69bf3f40abee7a-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1283)

<a id="type-69bf3f40abee7a-8fb880"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1289)

<a id="type-69bf3f40abee7a-35c9aa"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutTagA, SparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1304)

<a id="type-ed7de0bd105e49"></a> **`HostCollectiveMainloop`**。

<a id="type-ed7de0bd105e49-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L363)

<a id="type-ed7de0bd105e49-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L364)

<a id="type-ed7de0bd105e49-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L367)

<a id="type-ed7de0bd105e49-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L368)

<a id="type-ed7de0bd105e49-ac04f4"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1280)

<a id="type-ed7de0bd105e49-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1283)

<a id="type-ed7de0bd105e49-8fb880"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1289)

<a id="type-ed7de0bd105e49-35c9aa"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutTagA, SparseConfig, arch::Sm100>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1304)

<a id="type-ebf4371b122a2c"></a> **`HostCollectiveMainloop`**。

<a id="type-ebf4371b122a2c-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L302)

<a id="type-ebf4371b122a2c-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L303)

<a id="type-ebf4371b122a2c-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L308)

<a id="type-ebf4371b122a2c-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L309)

<a id="type-49c601bb319fe0"></a> **`HostCollectiveMainloop`**。

<a id="type-49c601bb319fe0-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L302)

<a id="type-49c601bb319fe0-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L303)

<a id="type-49c601bb319fe0-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L308)

<a id="type-49c601bb319fe0-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L309)

<a id="type-f6ac6c8c8b78f7"></a> **`HostCollectiveMainloop`**。

<a id="type-f6ac6c8c8b78f7-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L369)

<a id="type-f6ac6c8c8b78f7-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L370)

<a id="type-f6ac6c8c8b78f7-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L373)

<a id="type-f6ac6c8c8b78f7-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L374)

<a id="type-c8f6c56172dfc9"></a> **`HostCollectiveMainloopSparse`**。

<a id="type-c8f6c56172dfc9-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L641)

<a id="type-c8f6c56172dfc9-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L642)

<a id="type-c8f6c56172dfc9-ac04f4"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L647)

<a id="type-c8f6c56172dfc9-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L650)

<a id="type-c8f6c56172dfc9-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L653)

<a id="type-c8f6c56172dfc9-8fb880"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L654)

<a id="type-c8f6c56172dfc9-335c83"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L664)

<a id="type-b42820a7229e3e"></a> **`HostCollectiveMainloopSparse`**。

<a id="type-b42820a7229e3e-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L641)

<a id="type-b42820a7229e3e-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L642)

<a id="type-b42820a7229e3e-ac04f4"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L647)

<a id="type-b42820a7229e3e-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L650)

<a id="type-b42820a7229e3e-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L653)

<a id="type-b42820a7229e3e-8fb880"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L654)

<a id="type-b42820a7229e3e-335c83"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L664)

<a id="type-0565c2f02bde8b"></a> **`HostCollectiveMainloopSparse`**。

<a id="type-0565c2f02bde8b-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L641)

<a id="type-0565c2f02bde8b-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L642)

<a id="type-0565c2f02bde8b-ac04f4"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L647)

<a id="type-0565c2f02bde8b-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L650)

<a id="type-0565c2f02bde8b-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L653)

<a id="type-0565c2f02bde8b-8fb880"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L654)

<a id="type-0565c2f02bde8b-335c83"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L664)

<a id="type-9e02c41b454156"></a> **`HostCollectiveMainloopSparse`**。

<a id="type-9e02c41b454156-44862f"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L647)

<a id="type-9e02c41b454156-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L648)

<a id="type-9e02c41b454156-ac04f4"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `decltype(SparseConfig::deduce_layoutA_tag(LayoutA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L653)

<a id="type-9e02c41b454156-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L656)

<a id="type-9e02c41b454156-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L659)

<a id="type-9e02c41b454156-8fb880"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L660)

<a id="type-9e02c41b454156-335c83"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L670)

<a id="type-4e47b3ef6812fd"></a> **`HostColumnReduce`**。

<a id="type-4e47b3ef6812fd-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L746)

<a id="type-4e47b3ef6812fd-0a652b"></a> 元素或操作数表示 `ElementDst` 在此特化采用 `conditional_t<FinalReduction, ElementReduce, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L748)

<a id="type-d44d467c2ec1b4"></a> **`HostColumnReduce`**。

<a id="type-d44d467c2ec1b4-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L750)

<a id="type-d44d467c2ec1b4-0a652b"></a> 元素或操作数表示 `ElementDst` 在此特化采用 `conditional_t<FinalReduction, ElementReduce, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L752)

<a id="type-74706b028e525b"></a> **`HostColumnReduce`**。

<a id="type-74706b028e525b-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L746)

<a id="type-74706b028e525b-0a652b"></a> 元素或操作数表示 `ElementDst` 在此特化采用 `conditional_t<FinalReduction, ElementReduce, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L748)

<a id="type-f6f3f49ce15ed7"></a> **`HostRowBroadcast`**。

<a id="type-f6f3f49ce15ed7-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L225)

<a id="type-87735191a42f0e"></a> **`HostRowBroadcast`**。

<a id="type-87735191a42f0e-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L225)

<a id="type-f988ad1cb0305a"></a> **`HostRowBroadcast`**。

<a id="type-f988ad1cb0305a-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L225)

<a id="type-043abd4600b701"></a> **`HostRowReduce`**。

<a id="type-043abd4600b701-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L628)

<a id="type-043abd4600b701-0a652b"></a> 元素或操作数表示 `ElementDst` 在此特化采用 `conditional_t<FinalReduction, ElementReduce, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L630)

<a id="type-375426810fdfdd"></a> **`HostRowReduce`**。

<a id="type-375426810fdfdd-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L629)

<a id="type-375426810fdfdd-0a652b"></a> 元素或操作数表示 `ElementDst` 在此特化采用 `conditional_t<FinalReduction, ElementReduce, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L631)

<a id="type-2a2b3bd7dde4c2"></a> **`HostRowReduce`**。

<a id="type-2a2b3bd7dde4c2-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L628)

<a id="type-2a2b3bd7dde4c2-0a652b"></a> 元素或操作数表示 `ElementDst` 在此特化采用 `conditional_t<FinalReduction, ElementReduce, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L630)

<a id="type-bb6e1eeab79847"></a> **`HostScalarReduce`**。

<a id="type-bb6e1eeab79847-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L864)

<a id="type-fc9752e923630d"></a> **`HostScalarReduce`**。

<a id="type-fc9752e923630d-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L871)

<a id="type-03a16d78280354"></a> **`HostScalarReduce`**。

<a id="type-03a16d78280354-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L864)

<a id="type-1d9abb3dd2deae"></a> **`HostTensor`**。

<a id="type-1d9abb3dd2deae-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor.h#L90)

<a id="type-614bdb2dee9601"></a> **`HostTensorPlanarComplex`**。

<a id="type-614bdb2dee9601-8c47cc"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `TensorRefPlanarComplex<Element, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L90)

<a id="type-614bdb2dee9601-0361b8"></a> 张量视图 `TensorView` 在此特化采用 `TensorViewPlanarComplex<Element, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L96)

<a id="type-fcd8485bfe0e30"></a> **`IdentityTensorLayout`**。

<a id="type-fcd8485bfe0e30-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref.h#L69)

<a id="type-83d35ac3335721"></a> **`IdentityTensorLayout`**。

<a id="type-83d35ac3335721-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref.h#L69)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
