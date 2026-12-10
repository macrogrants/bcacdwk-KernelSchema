# SM100 collective · 编译时的形状与类型条件（15）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_mma_mixed_tma_cpasync_warpspecialized · `CollectiveMma`

<a id="gate-df30d7e4d658af48"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L177)

<a id="gate-9ea57ff4c2aa3594"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@71275920 第 177 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L177)

<a id="gate-9aefa9a8ed06c695"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@b46b16d0 第 180 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L180)

<a id="gate-e05040a52fc577ce"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L201)

<a id="gate-cce14b0521555b3e"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 201 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L201)

<a id="gate-8989d641ec5fa52e"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L201)

<a id="gate-a32259c810af1a75"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@71275920 第 201 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L201)

<a id="gate-5b6db921065e7648"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@b46b16d0 第 204 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L204)

<a id="gate-67a49661c150c70a"></a> `IsRuntimeDataTypeA` 必须等于 `IsRuntimeDataTypeB`。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L140)

<a id="gate-5fa88a9e711794d2"></a> `IsRuntimeDataTypeA` 必须等于 `IsRuntimeDataTypeB`。 [hpc-ops@383b07ad 第 140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L140)

<a id="gate-62e52a94d77e3f88"></a> `IsRuntimeDataTypeA` 必须等于 `IsRuntimeDataTypeB`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L140)

<a id="gate-3d0722a48fa3d24c"></a> `IsRuntimeDataTypeA` 必须等于 `IsRuntimeDataTypeB`。 [cutlass@71275920 第 140 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L140)

<a id="gate-16e2204067202b94"></a> `IsRuntimeDataTypeA` 必须等于 `IsRuntimeDataTypeB`。 [cutlass@b46b16d0 第 143 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L143)

<a id="gate-486c0565436c8778"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L202)

<a id="gate-807436574ebec106"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 202 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L202)

<a id="gate-87f5b7bbe15fc3dd"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L202)

<a id="gate-072cec4b64203f2e"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@71275920 第 202 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L202)

<a id="gate-babfe7f7f81ed2df"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@b46b16d0 第 205 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L205)

<a id="gate-95542a29662c03a9"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L171)

<a id="gate-232517f1ec0767aa"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 171 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L171)

<a id="gate-875ede3e1aeef4d7"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 171 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L171)

<a id="gate-0f7bc5a2ae6b2cf3"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@71275920 第 171 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L171)

<a id="gate-ea36ad0139229175"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@b46b16d0 第 174 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L174)

<a id="gate-5896a5b2727e1430"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L179)

<a id="gate-aa5a92470faec647"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 179 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L179)

<a id="gate-7ea94b448e24c708"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 179 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L179)

<a id="gate-36f6f2e9a77a8caf"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@71275920 第 179 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L179)

<a id="gate-3719a8f3e4e8a72e"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@b46b16d0 第 182 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L182)

<a id="gate-95e75e873e02f387"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L117)

<a id="gate-4c37d2480530651f"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 118 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L118)

<a id="gate-3c9bde6580b537a2"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L118)

<a id="gate-432556d34a84b9a8"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@71275920 第 118 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L118)

<a id="gate-87558e837eec8829"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@b46b16d0 第 121 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L121)

<a id="gate-56833c898f03f00d"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="gate-6334b7bf51e49109"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 166 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="gate-ca7995ae6d98d117"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="gate-4237410c386642f5"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@71275920 第 166 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="gate-06cf7a9ec31b7123"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@b46b16d0 第 169 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L169)

<a id="gate-ddda872bf085d6f2"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L174)

<a id="gate-ec1886de680070a7"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 174 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L174)

<a id="gate-484fd3f2d7b2e71a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 174 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L174)

<a id="gate-0cfbf2bba35b410f"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@71275920 第 174 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L174)

<a id="gate-14b1b65bf47ba1e6"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@b46b16d0 第 177 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L177)

<a id="gate-d8943853d89fdeca"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 105 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L105)

<a id="gate-9fdc8a525af6b4b7"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@f3fde583 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L105)

<a id="gate-d2351c129734b95c"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@71275920 第 105 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L105)

<a id="gate-37bb86d4a7d0615f"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@b46b16d0 第 107 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L107)

<a id="gate-e09acb25401f940f"></a> `size(ClusterShape{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 106 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L106)

<a id="gate-b41add9ad0bf8d2b"></a> `size(ClusterShape{})` 必须等于 `1`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L106)

<a id="gate-96d12a9faa6136da"></a> `size(ClusterShape{})` 必须等于 `1`。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L106)

<a id="gate-d01748d6ae30999f"></a> `size(ClusterShape{})` 必须等于 `1`。 [cutlass@b46b16d0 第 108 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L108)

<a id="gate-42189073315c3e96"></a> `size(typename TiledMma::AtomThrID{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 108 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L108)

<a id="gate-63169894304356f0"></a> `size(typename TiledMma::AtomThrID{})` 必须等于 `1`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L108)

<a id="gate-a7fca7652ec9f3fa"></a> `size(typename TiledMma::AtomThrID{})` 必须等于 `1`。 [cutlass@71275920 第 108 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L108)

<a id="gate-52636548e111f188"></a> `size(typename TiledMma::AtomThrID{})` 必须等于 `1`。 [cutlass@b46b16d0 第 110 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L110)

## sm100_mma_mixed_tma_cpasync_warpspecialized · `Params`

<a id="gate-363d503ac4f95a01"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L257)

## sm100_mma_warpspecialized · `CollectiveMma`

<a id="gate-6a790457f238bb19"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L163)

<a id="gate-4d31c3aaff126008"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 160 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L160)

<a id="gate-37dc92546aab611d"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L160)

<a id="gate-38bce009bb2def2b"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 162 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L162)

<a id="gate-962ee69e92b4e5e2"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L171)

<a id="gate-13817bc2c52e17e6"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 168 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L168)

<a id="gate-b2a262af853242b4"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L168)

<a id="gate-2e689476d189707f"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 170 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L170)

<a id="gate-ff41d6b57ea3b992"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L165)

<a id="gate-04563210f0625baa"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 162 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L162)

<a id="gate-2cd19d1ced3c10f6"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L162)

<a id="gate-0a01825f3993b7bc"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 164 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L164)

<a id="gate-50c415a9bda9eb5b"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L173)

<a id="gate-c461b6cfbdbdbd1e"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 170 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L170)

<a id="gate-c9d8f4be4f64a9a1"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L170)

<a id="gate-fe0ac9e5e29e08b1"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 172 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L172)

<a id="gate-a5156e3a48de0d00"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L139)

<a id="gate-0b17de2f135065c1"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [hpc-ops@383b07ad 第 136 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L136)

<a id="gate-5ced44e7c529ef38"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L136)

<a id="gate-facaba4bec5f86d7"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@df18f5e4 第 138 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L138)

<a id="gate-364a754b3a2d145b"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L191)

<a id="gate-4731e50a9ce341f5"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 188 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L188)

<a id="gate-3569a4777ec21176"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L188)

<a id="gate-3e4648dc85554a04"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 190 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L190)

<a id="gate-a8158e0e69a6dedc"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L192)

<a id="gate-8aff02922a6ec2c5"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 189 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L189)

<a id="gate-3a843e2efdd23bb7"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 189 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L189)

<a id="gate-0a79d09a01cf4d57"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 191 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L191)

<a id="gate-ac67603cc117b5f2"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L167)

<a id="gate-bf9afbfc8d80ced4"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 164 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L164)

<a id="gate-aa9ab3a060f56e77"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L164)

<a id="gate-9f7e15555441e91c"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@df18f5e4 第 166 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L166)

<a id="gate-4ddfbe3a70b4390d"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L175)

<a id="gate-c12b0bc7005cf916"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 172 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L172)

<a id="gate-ce90a749d20c8781"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L172)

<a id="gate-1811409b25270faf"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@df18f5e4 第 174 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L174)

<a id="gate-d4b9b4788a9e70c5"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L119)

<a id="gate-91dd4cb1f7c84d66"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 116 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L116)

<a id="gate-9bd2737f7a9e2dff"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L116)

<a id="gate-62f26c12791ec85b"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@df18f5e4 第 118 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L118)

<a id="gate-42db54efebba38b0"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L162)

<a id="gate-5953bfffc965c703"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L159)

<a id="gate-dfe8240e73c7ae8e"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L159)

<a id="gate-e8866554280ccc48"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L161)

<a id="gate-1fbe2cbaf52402fe"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 170 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L170)

<a id="gate-a3525b25de87a610"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 167 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L167)

<a id="gate-1987ee61bf735da0"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L167)

<a id="gate-47d2eea19d2beb15"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 169 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L169)

## sm100_mma_warpspecialized · `LoadParams::MmaParams::mma`

<a id="gate-38cf268630501f07"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L661)

<a id="gate-7e5881d490856366"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 658 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L658)

<a id="gate-08a5d1a7cc6fcfbb"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 658 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L658)

<a id="gate-775c5577710281f9"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 659 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L659)

<a id="gate-8d9038fe0ffeaf08"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L662)

<a id="gate-eb8969582bacade8"></a> `rank(FrgLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 659 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L659)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
