# SM100 collective · 编译时的形状与类型条件（16）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_mma_warpspecialized · `LoadParams::MmaParams::mma`

<a id="gate-d319dee8776c2006"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 659 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L659)

<a id="gate-1d638ddbd82bc567"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@df18f5e4 第 660 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L660)

## sm100_mma_warpspecialized · `LoadParams::MmaParams::mma_init`

<a id="gate-01c781fd0b1c4a59"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 564 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L564)

<a id="gate-064d371c8bd8689f"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 561 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L561)

<a id="gate-80bca9744651dd5b"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 561 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L561)

<a id="gate-1526e8572197067a"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@df18f5e4 第 562 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L562)

<a id="gate-73ae2c3f21b9cff9"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 565 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L565)

<a id="gate-f031d966255f29bb"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 562 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L562)

<a id="gate-c4a8fe5550395a83"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 562 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L562)

<a id="gate-b8b2fd49adbd3726"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@df18f5e4 第 563 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L563)

## sm100_mma_warpspecialized_blockwise_scaling · `CollectiveMma`

<a id="gate-fa6472582fa95a1f"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L219)

<a id="gate-06372d0cfa5b711a"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 216 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L216)

<a id="gate-91f746df057ac935"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L216)

<a id="gate-2a7ad4852169fee6"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L211)

<a id="gate-9693a3745d59f5d4"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 227 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L227)

<a id="gate-4afe7ae3b3c59d5b"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 224 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L224)

<a id="gate-f3c6f8f73a08bc84"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 224 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L224)

<a id="gate-ae191d6570b83e2d"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 219 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L219)

<a id="gate-0f9044bb312009d6"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L221)

<a id="gate-3aae4cc16847b56c"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 218 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L218)

<a id="gate-6fe53d4701cd22b6"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L218)

<a id="gate-330d1a4a82eee6dd"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 213 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L213)

<a id="gate-5492834b340beef3"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L229)

<a id="gate-ccc8a4b19deddd13"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 226 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L226)

<a id="gate-bf184316e671101e"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 226 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L226)

<a id="gate-9fd7ffc7f114e3de"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 221 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L221)

<a id="gate-7e3bff725d4d92d7"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 173 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L173)

<a id="gate-58623fa8079f25e8"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [hpc-ops@383b07ad 第 170 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L170)

<a id="gate-f5a846781f0e9ade"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 170 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L170)

<a id="gate-3880006066168d57"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@df18f5e4 第 176 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L176)

<a id="gate-7af43dddc6061a94"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L247)

<a id="gate-50e99de0ef8e9aba"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 244 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L244)

<a id="gate-ecc823fdeb7387dc"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 244 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L244)

<a id="gate-99908f5744ff87a3"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 239 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L239)

<a id="gate-157386efd19a3ef2"></a> `ScaleGranularityK % size<2>(typename TiledMma::AtomShape_MNK{})` 必须等于 `0`。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L143)

<a id="gate-ed2c4eb329e03f0c"></a> `ScaleGranularityK % size<2>(typename TiledMma::AtomShape_MNK{})` 必须等于 `0`。 [hpc-ops@383b07ad 第 140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L140)

<a id="gate-73cf18746a5cf2df"></a> `ScaleGranularityK % size<2>(typename TiledMma::AtomShape_MNK{})` 必须等于 `0`。 [cutlass@f3fde583 第 140 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L140)

<a id="gate-91565f663ac1bbb9"></a> `ScaleGranularityK % size<2>(typename TiledMma::AtomShape_MNK{})` 必须等于 `0`。 [cutlass@df18f5e4 第 141 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L141)

<a id="gate-4ff1a76b1bd89d6a"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L248)

<a id="gate-e5b2f9f5ca0cb724"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 245 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L245)

<a id="gate-faadfde2a73c5fc4"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 245 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L245)

<a id="gate-f2deda709b4aa0aa"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 240 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L240)

<a id="gate-eb4552373e5986e4"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L223)

<a id="gate-00fb41a5cf89cf5a"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 220 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L220)

<a id="gate-85018019760307b3"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L220)

<a id="gate-63afd602c9ea8625"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@df18f5e4 第 215 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L215)

<a id="gate-45aa9110df851b24"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L231)

<a id="gate-3c34c4ae83735f11"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 228 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L228)

<a id="gate-9fe153f5f4a7104a"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 228 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L228)

<a id="gate-2623ca959ddd7bdf"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@df18f5e4 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L223)

<a id="gate-feda23d7395ca874"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L153)

<a id="gate-b00db43a41fc1fc3"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 150 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L150)

<a id="gate-43f8ba69bbc7cc61"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L150)

<a id="gate-0cb0907fdcd7675c"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@df18f5e4 第 154 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L154)

<a id="gate-70e7544f784d224a"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L218)

<a id="gate-04de6191269c066f"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 215 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L215)

<a id="gate-1fda23b31ad2acb9"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L215)

<a id="gate-568054dddf7a4636"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 210 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L210)

<a id="gate-c912dc8a160aae20"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L226)

<a id="gate-e6c36e15a9fe9327"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 223 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L223)

<a id="gate-a85c8b83c949e05a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L223)

<a id="gate-72d3b31e7bde405c"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 218 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L218)

<a id="gate-58071f04c66313a9"></a> `size<0>(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@df18f5e4 第 159 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L159)

<a id="gate-0671dfbe649818b9"></a> `size<0>(CtaShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@e8ecfad7 第 158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L158)

<a id="gate-4ee2666dd78dd39f"></a> `size<0>(CtaShape_MNK{})` 最小为 `ScaleGranularityM`。 [hpc-ops@383b07ad 第 155 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L155)

<a id="gate-8237bd138480663f"></a> `size<0>(CtaShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@f3fde583 第 155 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L155)

<a id="gate-e31cac394b0ce78b"></a> `size<0>(CtaShape_MNK{})` 最小为 `ScaleGranularityM`。 [cutlass@df18f5e4 第 161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L161)

<a id="gate-78d4e003b9badb9a"></a> 同时满足：（`size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除）；（`ScaleGranularityM` 最大为 `size<0>(TileShape{})`）。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L132)

<a id="gate-801d15edf85a632c"></a> 同时满足：（`size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除）；（`ScaleGranularityM` 最大为 `size<0>(TileShape{})`）。 [hpc-ops@383b07ad 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L129)

<a id="gate-2b241acb1004d1f1"></a> 同时满足：（`size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除）；（`ScaleGranularityM` 最大为 `size<0>(TileShape{})`）。 [cutlass@f3fde583 第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L129)

<a id="gate-f58519272bc213cd"></a> 同时满足：（`size<0>(TileShape{})` 可被 `ScaleGranularityM` 整除）；（`ScaleGranularityM` 最大为 `size<0>(TileShape{})`）。 [cutlass@df18f5e4 第 130 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L130)

<a id="gate-a092c1a8b2ee827a"></a> `size<1, 0>(LayoutSFA{})` 必须等于 `size<1, 0>(LayoutSFB{})`。 [cutlass@e8ecfad7 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L138)

<a id="gate-a69d6b1d4cd67f27"></a> `size<1, 0>(LayoutSFA{})` 必须等于 `size<1, 0>(LayoutSFB{})`。 [hpc-ops@383b07ad 第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L135)

<a id="gate-902424c603c8adb4"></a> `size<1, 0>(LayoutSFA{})` 必须等于 `size<1, 0>(LayoutSFB{})`。 [cutlass@f3fde583 第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L135)

<a id="gate-e6508b6fe11af3ab"></a> `size<1, 0>(LayoutSFA{})` 必须等于 `size<1, 0>(LayoutSFB{})`。 [cutlass@df18f5e4 第 136 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L136)

<a id="gate-5e57a5c8d326b2b0"></a> `size<1>(CtaShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L159)

<a id="gate-3c5c49bee6020ff9"></a> `size<1>(CtaShape_MNK{})` 最小为 `ScaleGranularityN`。 [hpc-ops@383b07ad 第 156 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L156)

<a id="gate-2db643459aeb3d9c"></a> `size<1>(CtaShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L156)

<a id="gate-7254f5ccb3f24c26"></a> `size<1>(CtaShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@df18f5e4 第 162 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L162)

<a id="gate-f95ccdbe4f02470a"></a> 同时满足：（`size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除）；（`ScaleGranularityN` 最大为 `size<1>(TileShape{})`）。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L136)

<a id="gate-ee873864786e6e3a"></a> 同时满足：（`size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除）；（`ScaleGranularityN` 最大为 `size<1>(TileShape{})`）。 [hpc-ops@383b07ad 第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L133)

<a id="gate-598daf1e4c7087df"></a> 同时满足：（`size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除）；（`ScaleGranularityN` 最大为 `size<1>(TileShape{})`）。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L133)

<a id="gate-b8e3e037aa7d75da"></a> 同时满足：（`size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除）；（`ScaleGranularityN` 最大为 `size<1>(TileShape{})`）。 [cutlass@df18f5e4 第 134 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L134)

<a id="gate-e3f5c8450f950bf2"></a> `size<2>(CtaShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@e8ecfad7 第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L160)

<a id="gate-e99bda23252b693e"></a> `size<2>(CtaShape_MNK{})` 最小为 `ScaleGranularityK`。 [hpc-ops@383b07ad 第 157 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L157)

<a id="gate-e222996aa69f81a5"></a> `size<2>(CtaShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L157)

<a id="gate-b06664e743d9a3ea"></a> `size<2>(CtaShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@df18f5e4 第 163 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L163)

<a id="gate-f231ab6d77cfb68c"></a> 同时满足：（`size<2>(TileShape{})` 可被 `ScaleGranularityK` 整除）；（`ScaleGranularityK` 最大为 `size<2>(TileShape{})`）。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L142)

<a id="gate-818b2e40b6297dea"></a> 同时满足：（`size<2>(TileShape{})` 可被 `ScaleGranularityK` 整除）；（`ScaleGranularityK` 最大为 `size<2>(TileShape{})`）。 [hpc-ops@383b07ad 第 139 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L139)

<a id="gate-e5b1efb443d8b3e9"></a> 同时满足：（`size<2>(TileShape{})` 可被 `ScaleGranularityK` 整除）；（`ScaleGranularityK` 最大为 `size<2>(TileShape{})`）。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L139)

<a id="gate-1c46599d64e377ac"></a> 同时满足：（`size<2>(TileShape{})` 可被 `ScaleGranularityK` 整除）；（`ScaleGranularityK` 最大为 `size<2>(TileShape{})`）。 [cutlass@df18f5e4 第 140 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L140)

## sm100_mma_warpspecialized_blockwise_scaling · `MmaParams::AccumTransformParams::accum`

<a id="gate-58a73b8ea364f047"></a> `cosize(tTR_rSFA_layout)` 必须等于 `size(tTR_rSFA_compact)`。 [cutlass@e8ecfad7 第 1175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1175)

<a id="gate-a365c565e5833b3f"></a> `cosize(tTR_rSFA_layout)` 必须等于 `size(tTR_rSFA_compact)`。 [hpc-ops@383b07ad 第 1172 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1172)

<a id="gate-5189ff46c3affd65"></a> `cosize(tTR_rSFA_layout)` 必须等于 `size(tTR_rSFA_compact)`。 [cutlass@f3fde583 第 1172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1172)

<a id="gate-ec497d7e88beb7d7"></a> `cosize(tTR_rSFB_layout)` 必须等于 `size(tTR_rSFB_compact)`。 [cutlass@e8ecfad7 第 1176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1176)

<a id="gate-687e56be42a84d58"></a> `cosize(tTR_rSFB_layout)` 必须等于 `size(tTR_rSFB_compact)`。 [hpc-ops@383b07ad 第 1173 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1173)

<a id="gate-f168e15f9f139acf"></a> `cosize(tTR_rSFB_layout)` 必须等于 `size(tTR_rSFB_compact)`。 [cutlass@f3fde583 第 1173 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1173)

<a id="gate-000ab03533a28c60"></a> `rank(decltype(tTR_sSFA_epi){})` 必须等于 `7`。 [cutlass@e8ecfad7 第 1149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1149)

<a id="gate-659b38381ea646ff"></a> `rank(decltype(tTR_sSFA_epi){})` 必须等于 `7`。 [hpc-ops@383b07ad 第 1146 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1146)

<a id="gate-1831cb2bfc5f5237"></a> `rank(decltype(tTR_sSFA_epi){})` 必须等于 `7`。 [cutlass@f3fde583 第 1146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1146)

<a id="gate-65b697633ceb0da3"></a> `size<0>(EpilogueTile{})` 最大为 `size<0>(CtaShape_MNK{})`。 [cutlass@e8ecfad7 第 1098 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1098)

<a id="gate-3aafb988d9a1ce3e"></a> `size<0>(EpilogueTile{})` 最大为 `size<0>(CtaShape_MNK{})`。 [hpc-ops@383b07ad 第 1095 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1095)

<a id="gate-35799cde0a89931f"></a> `size<0>(EpilogueTile{})` 最大为 `size<0>(CtaShape_MNK{})`。 [cutlass@f3fde583 第 1095 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1095)

<a id="gate-164adfbaf10314bd"></a> `sSFA 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@e8ecfad7 第 1119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1119)

<a id="gate-67b7f4eb06ff39c4"></a> `sSFA 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [hpc-ops@383b07ad 第 1116 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1116)

<a id="gate-9a6fda0d47385cca"></a> `sSFA 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@f3fde583 第 1116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1116)

<a id="gate-9110d6c23b1d6b59"></a> `sSFB 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@e8ecfad7 第 1131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1131)

<a id="gate-ac19e6a42a5765e9"></a> `sSFB 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [hpc-ops@383b07ad 第 1128 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1128)

<a id="gate-9ab07e3bd9ce25c6"></a> `sSFB 的 mode 0 长度` 必须等于 `tAcc 的 mode 0 长度`。 [cutlass@f3fde583 第 1128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1128)

<a id="gate-4de43c314c53c79a"></a> `size<1>(EpilogueTile{})` 最大为 `size<1>(CtaShape_MNK{})`。 [cutlass@e8ecfad7 第 1099 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L1099)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
