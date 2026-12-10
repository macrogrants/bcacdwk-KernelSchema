# SM100 · 内核配置如何取值（25）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8263a77f28593"></a> `CollectiveMma`。缩放项 `K_BLOCK_MMAS_PER_SCALE_K` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L142)

<a id="rule-b5c818fe2bd53"></a> `CollectiveMma`。缩放项 `K_BLOCK_MMAS_PER_SCALE_K` 取 `ScaleGranularityK / size<2>(typename TiledMma::AtomShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L145)

<a id="rule-0171c9ba99155"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1, 0>(InternalLayoutSFA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L157)

<a id="rule-14b8e6cb5dece"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1, 0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L160)

<a id="rule-2d02d8e8138d3"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1, 0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L157)

<a id="rule-f1fc66ff9eef0"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1, 0>(LayoutSFA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L137)

<a id="rule-1f82db364894c"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1, 0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L137)

<a id="rule-1f6bda935ffa9"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1, 0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L140)

<a id="rule-6d2f824fb58d0"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutScale{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L266)

<a id="rule-0b2da1c156b8a"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutScale{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L267)

<a id="rule-523da46981d81"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutScale{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L269)

<a id="rule-68749a18f3b81"></a> `CollectiveMma`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutScale{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L266)

<a id="rule-813a601f9f888"></a> `CollectiveMma`。缩放项 `ScaleGranularityMN` 取 `size<0,0>(LayoutScale{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L265)

<a id="rule-9291304619fae"></a> `CollectiveMma`。缩放项 `ScaleGranularityMN` 取 `size<0,0>(LayoutScale{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L266)

<a id="rule-e3224b0630f1a"></a> `CollectiveMma`。缩放项 `ScaleGranularityMN` 取 `size<0,0>(LayoutScale{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L268)

<a id="rule-d4959feaeb172"></a> `CollectiveMma`。缩放项 `ScaleGranularityMN` 取 `size<0,0>(LayoutScale{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L265)

<a id="rule-c060ba0536528"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L146)

<a id="rule-fd2b17d2021e4"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L149)

<a id="rule-02571cad247c6"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(InternalLayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L146)

<a id="rule-894bc1a9e2f25"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L127)

<a id="rule-b8e16aa3c8e77"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L127)

<a id="rule-40c4daa268e27"></a> `CollectiveMma`。缩放项 `ScaleGranularityM` 取 `size<0,0>(LayoutSFA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L130)

<a id="rule-07226540a4fb2"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L151)

<a id="rule-9a1110191b101"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L154)

<a id="rule-5323b5871f23c"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(InternalLayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L151)

<a id="rule-b8334a31c6381"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L131)

<a id="rule-726e4761b2626"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L131)

<a id="rule-3237ec059748f"></a> `CollectiveMma`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L134)

<a id="rule-7b49a6d3d1ac2"></a> `CollectiveMma`。缩放项 `ScaleK` 取 `get<1>(ScaleTileShape{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L278)

<a id="rule-94d05c679a40c"></a> `CollectiveMma`。缩放项 `ScaleKsPerTile` 取 `size<2>(TileShape{}) / ScaleGranularityK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L158)

<a id="rule-76b83675757ab"></a> `CollectiveMma`。缩放项 `ScaleKsPerTile` 取 `size<2>(TileShape{}) / ScaleGranularityK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L138)

<a id="rule-cc3ccc066a2cf"></a> `CollectiveMma`。缩放项 `ScaleKsPerTile` 取 `size<2>(TileShape{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L161)

<a id="rule-ad23a79fe92f7"></a> `CollectiveMma`。缩放项 `ScaleKsPerTile` 取 `size<2>(TileShape{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L158)

<a id="rule-79724b008da62"></a> `CollectiveMma`。缩放项 `ScaleKsPerTile` 取 `size<2>(TileShape{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L138)

<a id="rule-5e4a2f2f2c3ef"></a> `CollectiveMma`。缩放项 `ScaleKsPerTile` 取 `size<2>(TileShape{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L141)

<a id="rule-517c3e5d8f2b0"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L148)

<a id="rule-e9c988e84350d"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L128)

<a id="rule-fd1723dac1e8f"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L151)

<a id="rule-a4332d4f8c5b2"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L148)

<a id="rule-ecf0c5b0637fe"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L128)

<a id="rule-0d84f6e90a4cb"></a> `CollectiveMma`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L131)

<a id="rule-55563c1edee29"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L152)

<a id="rule-7252e0590b16f"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L132)

<a id="rule-88fcf191347c4"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L155)

<a id="rule-a1ab4616c83e6"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L152)

<a id="rule-dd4ab549451a3"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L132)

<a id="rule-d63f51015dcb2"></a> `CollectiveMma`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L135)

<a id="rule-8d9ea62da1c75"></a> `Constant`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L86)

<a id="rule-8b52f229704ad"></a> `Constant`。缩放项 `SCALE` 取 `float(D) ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L92)

<a id="rule-375a7a65c2419"></a> `ConvUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L120)

<a id="rule-d2be5199858cb"></a> `ConvUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L120)

<a id="rule-c1ccdc0af2971"></a> `ConvUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L120)

<a id="rule-c3fbd386f19b7"></a> `ConvUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L121)

<a id="rule-acbe26239272e"></a> `ConvUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L120)

<a id="rule-f8e8c4576bbe7"></a> `ConvUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L120)

<a id="rule-574e7a35c5cd8"></a> `ConvUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L128)

<a id="rule-f6ecf456d3f15"></a> `ConvUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L128)

<a id="rule-1b7148db489c2"></a> `ConvUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L128)

<a id="rule-ff59bcb54618f"></a> `ConvUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L129)

<a id="rule-d5d3953a21378"></a> `ConvUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L128)

<a id="rule-2d2f0faa8dc39"></a> `ConvUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L128)

<a id="rule-962a3d6f1b74f"></a> `ConvUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L133)

<a id="rule-b61de64a0d3d9"></a> `ConvUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L133)

<a id="rule-3fd4ad69a6a26"></a> `ConvUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L133)

<a id="rule-552dc05de9b02"></a> `ConvUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L134)

<a id="rule-bfa463bc9b313"></a> `ConvUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L133)

<a id="rule-db0983100792a"></a> `ConvUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L133)

<a id="rule-1c4efd6b8a3ef"></a> `ConvUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L134)

<a id="rule-61d74522041c5"></a> `ConvUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L134)

<a id="rule-fd6c2e02ff8e1"></a> `ConvUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L134)

<a id="rule-2c0f9523effe6"></a> `ConvUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L135)

<a id="rule-a8223aef37850"></a> `ConvUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L134)

<a id="rule-838cf535e0c5a"></a> `ConvUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L134)

<a id="rule-5b2ce44149f7e"></a> `ConvUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L112)

<a id="rule-3b8b0c2f0980c"></a> `ConvUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L112)

<a id="rule-dfe23b6e82a0d"></a> `ConvUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L112)

<a id="rule-4daaa600caf11"></a> `ConvUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L112)

<a id="rule-19f8d866a47f3"></a> `ConvUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L112)

<a id="rule-6a40fea152759"></a> `ConvUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-20ac24c940b31"></a> `ConvUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L113)

<a id="rule-32bbdee24a8fb"></a> `ConvUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-90018bce6aa41"></a> `ConvUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-6a2048c6b7a25"></a> `ConvUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-9f32b4281d1de"></a> `ConvUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-3472bcbc4ff77"></a> `ConvUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-2f29213416724"></a> `ConvUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L126)

<a id="rule-0d5ed64f927b9"></a> `ConvUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L126)

<a id="rule-0738a69d1e2c1"></a> `ConvUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L126)

<a id="rule-331ac2235f1e5"></a> `ConvUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L127)

<a id="rule-02870ca8c4d27"></a> `ConvUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L126)

<a id="rule-7f872050609bf"></a> `ConvUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L126)

<a id="rule-19d8194bf773a"></a> `ConvUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L127)

<a id="rule-f1a11206ceb74"></a> `ConvUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L127)

<a id="rule-5c2708f1c9c7f"></a> `ConvUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L127)

<a id="rule-24d3e220eb09e"></a> `ConvUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L128)

<a id="rule-37a3e55f406ec"></a> `ConvUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L127)

<a id="rule-948f98ae84409"></a> `ConvUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L127)

<a id="rule-202bcbefb94f1"></a> `ConvUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L124)

<a id="rule-f69d39143ec3f"></a> `ConvUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L124)

<a id="rule-0808d16b025c0"></a> `ConvUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L124)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
