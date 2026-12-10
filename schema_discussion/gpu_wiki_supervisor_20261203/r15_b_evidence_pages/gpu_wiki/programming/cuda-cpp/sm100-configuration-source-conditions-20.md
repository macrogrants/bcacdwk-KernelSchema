# SM100 · 内核配置如何取值（20）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3c8446d77ecb6"></a> `CollectiveBuilder`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1432)

<a id="rule-f6ead8f324703"></a> `CollectiveBuilder`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1431)

<a id="rule-5d3bc4f02d4ca"></a> `CollectiveBuilder`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L741)

<a id="rule-940a95d62215d"></a> `CollectiveBuilder`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1432)

<a id="rule-e08641a370ff3"></a> `CollectiveBuilder`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1480)

<a id="rule-c85037bd9417f"></a> `CollectiveBuilder`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1460)

<a id="rule-dba58f3df7024"></a> `CollectiveBuilder`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1433)

<a id="rule-4753765f69035"></a> `CollectiveBuilder`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1432)

<a id="rule-8e27b0a345249"></a> `CollectiveBuilder`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L742)

<a id="rule-97d9bfb39df7c"></a> `CollectiveBuilder`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1433)

<a id="rule-62a7c1f1dca13"></a> `CollectiveBuilder`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1481)

<a id="rule-0c9a5a01a32ee"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L126)

<a id="rule-48337df8d9c2c"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L195)

<a id="rule-9834fe1856260"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L249)

<a id="rule-d90979000c03d"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L126)

<a id="rule-c797bea00c56c"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L172)

<a id="rule-24c9cea1de1f2"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L195)

<a id="rule-bebfad8c17dfd"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L174)

<a id="rule-cf6109706b3d4"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L177)

<a id="rule-0854e303cd8f8"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L177)

<a id="rule-980bbadac6007"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L249)

<a id="rule-3aae22860dd75"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L249)

<a id="rule-e099a277b9e34"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0,0>(MmaShapeA_MK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L246)

<a id="rule-7da2858d762b0"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L147)

<a id="rule-09d5017f267d6"></a> `CollectiveBuilder`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L147)

<a id="rule-f64a6b6494077"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L240)

<a id="rule-9466b6f21baaf"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L173)

<a id="rule-9493acc0d8d8f"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L721)

<a id="rule-157f81a5560ac"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L240)

<a id="rule-8a38628bb5bdb"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L241)

<a id="rule-04f85681f331a"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L237)

<a id="rule-12322f50b8d5d"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L240)

<a id="rule-21532ba0df172"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L240)

<a id="rule-1a3825e07a7e2"></a> `CollectiveBuilder`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L173)

<a id="rule-f81e6f6129329"></a> `CollectiveBuilder`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1526)

<a id="rule-4044ac0a6f9c3"></a> `CollectiveBuilder`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1499)

<a id="rule-0afa3db9d879f"></a> `CollectiveBuilder`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1498)

<a id="rule-7c1a3bff6e773"></a> `CollectiveBuilder`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1499)

<a id="rule-bbfbdedad63b9"></a> `CollectiveBuilder`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1547)

<a id="rule-7d611b6da02de"></a> `CollectiveBuilder`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L153)

<a id="rule-6c9c0f319f4c4"></a> `CollectiveBuilder`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L156)

<a id="rule-e43bb727eb0c9"></a> `CollectiveBuilder`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L156)

<a id="rule-36e428138fd13"></a> `CollectiveBuilder`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L154)

<a id="rule-845c4a9686156"></a> `CollectiveBuilder`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L157)

<a id="rule-9e608df36475c"></a> `CollectiveBuilder`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L157)

<a id="rule-f021f96757647"></a> `CollectiveBuilder`。几何形状 `WarpShape_M` 取 `cute::size<0>(WarpShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1779)

<a id="rule-fc09ba82558d0"></a> `CollectiveBuilder`。几何形状 `WarpShape_M` 取 `cute::size<0>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1746)

<a id="rule-18fe98ce8aa38"></a> `CollectiveBuilder`。几何形状 `WarpShape_M` 取 `cute::size<0>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1745)

<a id="rule-377217ae52351"></a> `CollectiveBuilder`。几何形状 `WarpShape_M` 取 `cute::size<0>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1746)

<a id="rule-77f3eb9349301"></a> `CollectiveBuilder`。几何形状 `WarpShape_M` 取 `cute::size<0>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1800)

<a id="rule-6a525dbb984b2"></a> `CollectiveBuilder`。几何形状 `WarpShape_N` 取 `cute::size<1>(WarpShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1780)

<a id="rule-cfdb21a709a37"></a> `CollectiveBuilder`。几何形状 `WarpShape_N` 取 `cute::size<1>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1747)

<a id="rule-410f91ee37ab6"></a> `CollectiveBuilder`。几何形状 `WarpShape_N` 取 `cute::size<1>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1746)

<a id="rule-58a9423be4bb1"></a> `CollectiveBuilder`。几何形状 `WarpShape_N` 取 `cute::size<1>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1747)

<a id="rule-f20b71ec2d789"></a> `CollectiveBuilder`。几何形状 `WarpShape_N` 取 `cute::size<1>(WarpShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1801)

<a id="rule-420802e298496"></a> `CollectiveBuilder`。对齐要求 `SmemAlignmentOffsetA` 取 `cutlass::gemm::detail::is_mn_major_A<GmemLayoutATag>() ? 0 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L151)

<a id="rule-c3acfa56054eb"></a> `CollectiveBuilder`。对齐要求 `SmemAlignmentOffsetA` 取 `cutlass::gemm::detail::is_mn_major_A<GmemLayoutATag>() ? 0 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L154)

<a id="rule-a747073c1d8da"></a> `CollectiveBuilder`。对齐要求 `SmemAlignmentOffsetA` 取 `cutlass::gemm::detail::is_mn_major_A<GmemLayoutATag>() ? 0 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L154)

<a id="rule-9c754dfe3a1a2"></a> `CollectiveBuilder`。对齐要求 `SmemAlignmentOffsetB` 取 `cutlass::gemm::detail::is_mn_major_B<GmemLayoutBTag>() ? 0 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L152)

<a id="rule-dcc64a23d5014"></a> `CollectiveBuilder`。对齐要求 `SmemAlignmentOffsetB` 取 `cutlass::gemm::detail::is_mn_major_B<GmemLayoutBTag>() ? 0 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L155)

<a id="rule-7f8ca3eeeb6dc"></a> `CollectiveBuilder`。对齐要求 `SmemAlignmentOffsetB` 取 `cutlass::gemm::detail::is_mn_major_B<GmemLayoutBTag>() ? 0 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L155)

<a id="rule-2d96940ead84b"></a> `CollectiveBuilder`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L179)

<a id="rule-31150b8e1bd2c"></a> `CollectiveBuilder`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L183)

<a id="rule-10ab726a7de9a"></a> `CollectiveBuilder`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L179)

<a id="rule-3dc3ea3a7694c"></a> `CollectiveBuilder`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L179)

<a id="rule-220692b7a124b"></a> `CollectiveBuilder`。屏障 `MmaTrampolineBarrierStorage` 取 `sizeof(cutlass::arch::ClusterBarrier)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L245)

<a id="rule-4d412f540d069"></a> `CollectiveBuilder`。屏障 `MmaTrampolineBarrierStorage` 取 `sizeof(cutlass::arch::ClusterBarrier)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L140)

<a id="rule-75a7a72941a60"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrID>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L237)

<a id="rule-f62db0fe523c7"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L175)

<a id="rule-06a902c9624f8"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L231)

<a id="rule-c1534dfe0e916"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L134)

<a id="rule-5e42957421dc6"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L128)

<a id="rule-f50ee4f6113b2"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L179)

<a id="rule-37862e502de35"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L175)

<a id="rule-dbd0801cfd79d"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L175)

<a id="rule-13f3811c37b82"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L231)

<a id="rule-11f0a3ef4958c"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L236)

<a id="rule-6eb1a2b631a4c"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L134)

<a id="rule-7bb2324e9eb6b"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L134)

<a id="rule-eb36ce6efff5d"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L130)

<a id="rule-2a94de9532108"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L128)

<a id="rule-f2241dd9e99ad"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L132)

<a id="rule-b09fe754c6fec"></a> `CollectiveBuilder`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L131)

<a id="rule-dd6802ab17b91"></a> `CollectiveBuilder`。流水模式 `Mma2AccumPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L188)

<a id="rule-94137eaaf5433"></a> `CollectiveBuilder`。流水模式 `Mma2AccumPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L188)

<a id="rule-a4e083930ca55"></a> `CollectiveBuilder`。流水模式 `PipelineStages` 取 `size<1>(TileShape_MNK{}) == 64 ? PipelineStages_ / 2 * 2 : PipelineStages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L221)

<a id="rule-8f94ea6f13701"></a> `CollectiveBuilder`。流水模式 `PipelineStages` 取 `size<1>(TileShape_MNK{}) == 64 ? PipelineStages_ / 2 * 2 : PipelineStages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L220)

<a id="rule-3539577d90ed7"></a> `CollectiveBuilder`。流水模式 `Transform2MmaPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<TransformationStageCount>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L186)

<a id="rule-e63b27d220ef7"></a> `CollectiveBuilder`。流水模式 `Transform2MmaPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<TransformationStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L186)

<a id="rule-b217f940ec1de"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(AccumulatorNPerCta == 256) ? 1 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L275)

<a id="rule-9a93a32fe43e6"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(AccumulatorNPerCta == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L275)

<a id="rule-d251f3bb272e3"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(AccumulatorNPerCta == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L275)

<a id="rule-25c9c9851efe4"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(AccumulatorNPerCta == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L270)

<a id="rule-31c9309cb9a54"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L241)

<a id="rule-a78688924715b"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L722)

<a id="rule-e4b948e3c9f00"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L241)

<a id="rule-b4e33ba1ec3e3"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L242)

<a id="rule-d2300a9435a25"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L238)

<a id="rule-f0ff083b8e8e4"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L241)

<a id="rule-e463615ecee9c"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N == 256) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L241)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
