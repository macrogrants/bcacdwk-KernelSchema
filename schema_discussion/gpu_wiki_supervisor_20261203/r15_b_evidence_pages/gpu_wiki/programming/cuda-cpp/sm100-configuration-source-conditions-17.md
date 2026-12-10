# SM100 · 内核配置如何取值（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-de855596904c4"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFA` 取 `ScaleMsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L126)

<a id="rule-fe123de433de2"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFA` 取 `ScaleMsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L128)

<a id="rule-2d600f28cf37a"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFA` 取 `ScaleMsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L126)

<a id="rule-d64155cfbc5de"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFA` 取 `ScaleMsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L126)

<a id="rule-a68fb98f503f2"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。scale factor 配置 `ElementsPerSFACopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeA) / sizeof(Element))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L133)

<a id="rule-212842093b797"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。scale factor 配置 `ElementsPerSFACopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeA) / sizeof(Element))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L131)

<a id="rule-c716e79bdbf91"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。scale factor 配置 `ElementsPerSFACopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeA) / sizeof(Element))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L133)

<a id="rule-7b3f51e64c15e"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。scale factor 配置 `ElementsPerSFACopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeA) / sizeof(Element))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L131)

<a id="rule-7778fea2cb04a"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。scale factor 配置 `ElementsPerSFACopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeA) / sizeof(Element))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L131)

<a id="rule-c618c6ef99ca7"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFA * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L130)

<a id="rule-4dc137648524c"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFA * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L128)

<a id="rule-2f50db831e593"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFA * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L130)

<a id="rule-b37d31e548e09"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFA * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L128)

<a id="rule-6332c3cb0c150"></a> `::sm100_make_simt_gmem_tiled_copy_SFA`。分支 `条件分支 (size<0,1>(LayoutSFA{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFA >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFA * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L128)

<a id="rule-0c0578b9401fe"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L158)

<a id="rule-03f9fa3369f67"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L156)

<a id="rule-569bdeb6de3b9"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L158)

<a id="rule-4c614d4749f59"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L156)

<a id="rule-4e9a19b0999d1"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityK` 取 `size<1,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L156)

<a id="rule-eb0a490ad1fd3"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L156)

<a id="rule-021156509fc48"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L154)

<a id="rule-5e96a448834b5"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L156)

<a id="rule-e02dc1039d7ce"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L154)

<a id="rule-9f88bd81f2565"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleGranularityN` 取 `size<0,0>(LayoutSFB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L154)

<a id="rule-aed43678244fc"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L159)

<a id="rule-7bb5f8708a9d9"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L157)

<a id="rule-ec5741ecada29"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L159)

<a id="rule-df0d543b1768b"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L157)

<a id="rule-38ff010b88615"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleKsPerTile` 取 `size<2>(CtaShape_MNK{}) / ScaleGranularityK`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L157)

<a id="rule-7e9be9392178b"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleNsPerTile` 取 `size<1>(CtaShape_MNK{}) / ScaleGranularityN`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L157)

<a id="rule-b70c600632593"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleNsPerTile` 取 `size<1>(CtaShape_MNK{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L155)

<a id="rule-a41ede406f5ee"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleNsPerTile` 取 `size<1>(CtaShape_MNK{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L157)

<a id="rule-d3f18e352b6ba"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleNsPerTile` 取 `size<1>(CtaShape_MNK{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L155)

<a id="rule-c4402db174f4f"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。缩放项 `ScaleNsPerTile` 取 `size<1>(CtaShape_MNK{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L155)

<a id="rule-e95ee76030430"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFB` 取 `ScaleNsPerTile`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L162)

<a id="rule-202524ee3243b"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFB` 取 `ScaleNsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L160)

<a id="rule-109f88162de36"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFB` 取 `ScaleNsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L162)

<a id="rule-6460b63069c7a"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFB` 取 `ScaleNsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L160)

<a id="rule-3f285c9f07eaa"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)`。缩放项 `LeadingScalesPerTileSFB` 取 `ScaleNsPerTile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L160)

<a id="rule-b68db9b61bdce"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。scale factor 配置 `ElementsPerSFBCopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeB) / sizeof(Element))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L167)

<a id="rule-fa866c3486da7"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。scale factor 配置 `ElementsPerSFBCopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeB) / sizeof(Element))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L165)

<a id="rule-dd41d7aa67f4f"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。scale factor 配置 `ElementsPerSFBCopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeB) / sizeof(Element))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L167)

<a id="rule-37827b96014d2"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。scale factor 配置 `ElementsPerSFBCopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeB) / sizeof(Element))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L165)

<a id="rule-603d985615457"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。scale factor 配置 `ElementsPerSFBCopy` 取 `static_cast<int>(sizeof(ScaleCopyTypeB) / sizeof(Element))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L165)

<a id="rule-ec729179cf3cc"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFB * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L164)

<a id="rule-83e1587211959"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFB * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L162)

<a id="rule-7b219e938d2ee"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFB * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L164)

<a id="rule-d9e86d0d2b485"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFB * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L162)

<a id="rule-f5c13f04d7980"></a> `::sm100_make_simt_gmem_tiled_copy_SFB`。分支 `条件分支 (size<0,1>(LayoutSFB{}.stride()) == 1)，条件分支 (LeadingScalesPerTileSFB >= 32)`。对齐要求 `Alignment` 取 `cute::min(static_cast<int>(LeadingScalesPerTileSFB * sizeof(Element)) / 32, 16)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L162)

<a id="rule-d169a6f426535"></a> `::sm100_mqa_logits`。流水级数 `num_kv_stages` 取 `is_fp4 ? 10 : 5`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L179)

<a id="rule-c1ad2350b82de"></a> `::sm100_mqa_logits`。流水级数 `num_q_stages` 取 `3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L177)

<a id="rule-1dd69e029b271"></a> `::sm100_mqa_logits`。线程数 `num_math_threads` 取 `2 * 128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L176)

<a id="rule-f16203c9fc397"></a> `::sm100_mqa_logits`。线程数 `num_specialized_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L175)

<a id="rule-ea1e47d156d93"></a> `::sm100_mqa_logits_core_impl`。MMA 组织 `UMMA_K` 取 `kIsFP4 ? 64 : 32`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L87)

<a id="rule-006144fa62e74"></a> `::sm100_mqa_logits_core_impl`。MMA 组织 `UMMA_M` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L85)

<a id="rule-ff28829335c19"></a> `::sm100_mqa_logits_core_impl`。MMA 组织 `UMMA_N` 取 `BLOCK_Q * kNumHeads`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L86)

<a id="rule-f9b7b8698533a"></a> `::sm100_mqa_logits_core_impl`。warp 数 `kSpecWarpStart` 取 `kNumMathWarpGroups * 4`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L73)

<a id="rule-698806c8a6885"></a> `::sm100_mqa_logits_core_impl`。共享内存配置 `SMEM_KV_SIZE_PER_STAGE` 取 `SPLIT_KV * kNumQKBytesPerToken`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L93)

<a id="rule-6345e760d7d41"></a> `::sm100_mqa_logits_core_impl`。共享内存配置 `SMEM_Q_SIZE_PER_STAGE` 取 `BLOCK_Q * kNumHeads * kNumQKBytesPerToken`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L92)

<a id="rule-7d3ec95fc09ea"></a> `::sm100_mqa_logits_core_impl`。共享内存配置 `SMEM_SF_KV_SIZE_PER_STAGE` 取 `kIsFP4 ? (kNumSFKV * sizeof(int)) : (SPLIT_KV * sizeof(float))`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L95)

<a id="rule-ad58ab083f2bb"></a> `::sm100_mqa_logits_core_impl`。共享内存配置 `SMEM_SF_Q_SIZE_PER_STAGE` 取 `kIsFP4 ? (kRealNumSFQ * sizeof(int)) : 0`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L94)

<a id="rule-ba0084baac990"></a> `::sm100_mqa_logits_core_impl`。共享内存配置 `SMEM_WEIGHT_SIZE_PER_STAGE` 取 `BLOCK_Q * kNumHeads * sizeof(reduce_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L96)

<a id="rule-b0763c07878fa"></a> `::sm100_mqa_logits_core_impl`。寄存器项 `kNumMathRegisters` 取 `224`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L143)

<a id="rule-54e63e4a020bb"></a> `::sm100_mqa_logits_core_impl`。寄存器项 `kNumSpecializedRegisters` 取 `56`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L142)

<a id="rule-80c44974b31bb"></a> `::sm100_mqa_logits_core_impl`。流水级数 `kNumTmemStages` 取 `3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L83)

<a id="rule-555a87f1b409e"></a> `::sm100_paged_mqa_logits`。块配置 `BLOCK_Q` 取 `128 / kNumHeads`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L572)

<a id="rule-164ac2869f11d"></a> `::sm100_paged_mqa_logits`。块配置 `block_q` 取 `128 / num_heads`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L402)

<a id="rule-1ab38fdb5fd00"></a> `::sm100_paged_mqa_logits`。流水级数 `num_kv_stages` 取 `is_fp4 ? 10 : 5`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L399)

<a id="rule-ceca5e1cd220b"></a> `::sm100_paged_mqa_logits`。流水级数 `num_q_stages` 取 `3`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L397)

<a id="rule-c9adce9a6109b"></a> `::sm100_paged_mqa_logits`。线程数 `num_math_threads` 取 `2 * 128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L394)

<a id="rule-09f9da2158176"></a> `::sm100_paged_mqa_logits`。线程数 `num_specialized_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L393)

<a id="rule-74cf5804550f2"></a> `::sm100_paged_mqa_logits_metadata`。线程数 `num_threads` 取 `256`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_mqa_logits.hpp#L62)

<a id="rule-ae9761021ffd7"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_K` 取 `cute::size<2>(CtaShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L784)

<a id="rule-a94fa488f2113"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_K` 取 `cute::size<2>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L784)

<a id="rule-a0dd2950418f9"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_K` 取 `cute::size<2>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L648)

<a id="rule-722d6f15956ce"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_K` 取 `cute::size<2>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L648)

<a id="rule-a676078ea32ea"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_K` 取 `cute::size<2>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L779)

<a id="rule-3b2a9f7e95367"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L782)

<a id="rule-ddae30c8854fb"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L782)

<a id="rule-1427f96afb0c6"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L646)

<a id="rule-0ed042e1370a0"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L646)

<a id="rule-f9f4b9424f8cf"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_M` 取 `cute::size<0>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L777)

<a id="rule-7b3cb9d213e9d"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_common.inl#L783)

<a id="rule-a717a0fe22c5e"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L783)

<a id="rule-2e861bf975f2b"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_common.inl#L647)

<a id="rule-e87f804b1ce36"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_common.inl#L647)

<a id="rule-6dfb026b95915"></a> `::sm100_simt_f32_warp_shape_mnk_selector`。几何形状 `CtaShape_N` 取 `cute::size<1>(CtaShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L778)

<a id="rule-e1750838edef8"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。tile 配置 `EpiTileM` 取 `CtaM`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L123)

<a id="rule-b10c580ae9ed3"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。tile 配置 `EpiTileM` 取 `CtaM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L123)

<a id="rule-545cdf488869d"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。tile 配置 `EpiTileM` 取 `CtaM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L123)

<a id="rule-7c084fd4b39a5"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。tile 配置 `EpiTileM` 取 `CtaM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L123)

<a id="rule-1e420a2b89ca6"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。tile 配置 `EpiTileM` 取 `CtaM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L123)

<a id="rule-6101ccee8a0ac"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L118)

<a id="rule-f6f5b473e5d67"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L118)

<a id="rule-fb5602a75aa33"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L118)

<a id="rule-eff22b695170b"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L118)

<a id="rule-e73d4173e1962"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L118)

<a id="rule-d9e7acd88da01"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L119)

<a id="rule-de6ded3a85388"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L119)

<a id="rule-524da2073669c"></a> `::sm100_sparse_compute_tile_shape_or_override`。分支 `条件分支 (cute::is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L119)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
