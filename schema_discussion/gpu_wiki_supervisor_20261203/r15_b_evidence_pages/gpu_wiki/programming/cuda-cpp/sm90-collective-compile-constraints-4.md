# SM90 collective · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_gmma_builder · `CollectiveBuilder`

<a id="gate-de8ecce4099db1c3"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 396 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L396)

<a id="gate-8edce5a9c457f7a7"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 539 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L539)

<a id="gate-bcbe2575bbacf863"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 643 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L643)

<a id="gate-7c2a2a54ecfb757d"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 786 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L786)

<a id="gate-18f356deb4cebd47"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 889 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L889)

<a id="gate-2cc1d8d33116d921"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 993 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L993)

<a id="gate-6ba5b961d4575bdc"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 1095 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1095)

<a id="gate-bce477a0485dd7cb"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 232 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L232)

<a id="gate-4f778f569b731872"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 403 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L403)

<a id="gate-8d067db0a1d7a518"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 546 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L546)

<a id="gate-145beefa38cd89bc"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 650 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L650)

<a id="gate-8dae7277177744f4"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 793 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L793)

<a id="gate-a720fa18e7317d15"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 896 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L896)

<a id="gate-4328758c2e37f257"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 1000 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1000)

<a id="gate-12874a01f9c2c2f9"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 1102 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1102)

<a id="gate-dcfbf97df7ea6066"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 225 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L225)

<a id="gate-0e682c1567022246"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 394 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L394)

<a id="gate-9e9fd3f75abc2d92"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 535 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L535)

<a id="gate-7821dcf26d6141ba"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 637 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L637)

<a id="gate-3d4461668e124edf"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 780 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L780)

<a id="gate-12f89726701185fb"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 883 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L883)

<a id="gate-0115ecec6978956f"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 987 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L987)

<a id="gate-2dad487daea08714"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 1075 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1075)

<a id="gate-12ef7ee3f3c9950e"></a> `size<1,0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1,0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@e8ecfad7 第 1094 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1094)

<a id="gate-8c7db60818444c3e"></a> `size<1,0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1,0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@f3fde583 第 1087 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1087)

<a id="gate-3d4a29cdd292c488"></a> `size<1,0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1,0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@71275920 第 1094 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1094)

## sm90_gmma_builder_gated · `CollectiveBuilderGated`

<a id="gate-f25a445c90170e55"></a> 以下任选一项：（`IsFP8Input` 必须为假）；（同时满足：（`IsFP8Input` 必须为真）；（`IsArrayOfPointersGemm` 必须为假））。 [flashinfer@0cb2bc9b 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L94)

<a id="gate-d22b8b7005bcaeff"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 84 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L84)

<a id="gate-af199d73c970d668"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L183)

<a id="gate-8c39be17aebe9460"></a> `ElementA, ElementB` 必须满足受这条路径支持的 FP8 输入条件。 [flashinfer@0cb2bc9b 第 177 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L177)

<a id="gate-a893043c12a38b20"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 82 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L82)

<a id="gate-fc6986e7d33ab24e"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L173)

<a id="gate-7842ba431d1b332d"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L81)

<a id="gate-eab0ea1695839ae9"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L172)

## sm90_gmma_builder_interleaved · `CollectiveBuilderInterleaved`

<a id="gate-7dfdefef0882b147"></a> `IsWarpSpecializedTransposeB` 必须为假。 [flashinfer@0cb2bc9b 第 91 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L91)

<a id="gate-cb05255e371b7945"></a> 以下任选一项：（`ElementPairA_>::value ^ cute::is_tuple<ElementPairB_` 必须满足元组类型条件）；（同时满足：（`NeitherIsTuple` 必须为真）；（`sizeof_bits<ElementA>::value` 必须不同于 `sizeof_bits<ElementB>::value`））。 [flashinfer@0cb2bc9b 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L58)

<a id="gate-9c8236be951c1305"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L83)

<a id="gate-0b1a0b82627b78b7"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L78)

<a id="gate-b082e7046db613ef"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L77)

## sm90_gmma_builder_mixed_input · `CollectiveBuilderMixedInput`

<a id="gate-c9ed3c17fd6776e2"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`IsWarpSpecializedTransposeB` 必须为假）。 [flashinfer@0cb2bc9b 第 129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L129)

<a id="gate-23d999f529d06f18"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（以下任选一项：（`ElementA_>::value ^ cute::is_tuple<ElementB_` 必须满足元组类型条件）；（同时满足：（`NeitherIsTuple` 必须为真）；（`sizeof_bits<ElementA>::value` 必须不同于 `sizeof_bits<ElementB>::value`）））。 [flashinfer@0cb2bc9b 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L77)

<a id="gate-4b3523dd0ae2e61c"></a> 以下任选一项：（`IsMixedInput` 必须为假）；（`TiledMmaGmmaMajorB` 必须等于 `GMMA::Major::K`）；（`sizeof_bits<RealElementB>::value` 必须等于 `16`）。 [flashinfer@0cb2bc9b 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L146)

<a id="gate-f110b2ea3967f0c4"></a> 以下任选一项：（`IsMixedInput` 必须为真）；（`IsArrayOfPointersGemm` 必须为假）。 [flashinfer@0cb2bc9b 第 70 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L70)

<a id="gate-de4ccc82a198f5dd"></a> `SmemAlignment` 必须等于 `static_cast<int>(max(CollectiveOp::SmemAlignmentA, CollectiveOp::SmemAlignmentB))`。 [flashinfer@0cb2bc9b 第 229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L229)

<a id="gate-a9080b83635a950a"></a> 当 `编译分支 CUTLASS_SM90_COLLECTIVE_BUILDER_SUPPORTED` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L116)

<a id="gate-eb0fbe6dd7ab7726"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L111)

<a id="gate-f204f718db55e1b9"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 110 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L110)

## sm90_implicit_gemm_gmma_ss_warpspecialized · `::mma`

<a id="gate-52f8c8d4ade26734"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@e8ecfad7 第 690 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L690)

<a id="gate-dc591d04f3d54380"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@f3fde583 第 690 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L690)

<a id="gate-9537f9c608c8360f"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cutlass@df18f5e4 第 673 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L673)

<a id="gate-86a2a4c442b3ebfb"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 684 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L684)

<a id="gate-ffaad4bcc7229852"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 684 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L684)

<a id="gate-88bcad367e87140f"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 667 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L667)

<a id="gate-ceb1e0ceb0d20c8c"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 685 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L685)

<a id="gate-7b14f7dd4fd93bd4"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 685 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L685)

<a id="gate-bab430d751e7b3a2"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@df18f5e4 第 668 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L668)

<a id="gate-df77a85e8c16d388"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L661)

<a id="gate-5ac865dbc5039481"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 661 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L661)

<a id="gate-a9459f1520781a7d"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 644 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L644)

<a id="gate-1ebe82c10f44741b"></a> `A 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 680 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L680)

<a id="gate-2b498ca441a07f04"></a> `A 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 680 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L680)

<a id="gate-99e56116fc83f7cb"></a> `A 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@df18f5e4 第 663 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L663)

<a id="gate-fd1e858015d37cf1"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L681)

<a id="gate-c9fb8deaa1092823"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@f3fde583 第 681 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L681)

<a id="gate-08ce058551ba5b45"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@df18f5e4 第 664 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L664)

<a id="gate-92c8bf1191ecceb4"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 682 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L682)

<a id="gate-45138b572fec6d15"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 682 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L682)

<a id="gate-e4d52897e525f225"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@df18f5e4 第 665 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L665)

<a id="gate-fdc4a15565f6b7fd"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@e8ecfad7 第 683 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L683)

<a id="gate-df794c75e0f53562"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@f3fde583 第 683 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L683)

<a id="gate-1cf949650167c90c"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@df18f5e4 第 666 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L666)

## sm90_implicit_gemm_gmma_ss_warpspecialized · `CollectiveConv`

<a id="gate-7f189f4435bac793"></a> `size<0>(TileShape{})` 必须等于 `size<0>(SmemLayoutA{})`。 [cutlass@e8ecfad7 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L109)

<a id="gate-a25d1c58988e7be7"></a> `size<0>(TileShape{})` 必须等于 `size<0>(SmemLayoutA{})`。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L109)

<a id="gate-25695dd8484b1b46"></a> `size<0>(TileShape{})` 必须等于 `size<0>(SmemLayoutA{})`。 [cutlass@df18f5e4 第 110 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L110)

<a id="gate-51222393b6defe18"></a> `size<1>(TileShape{})` 必须等于 `size<0>(SmemLayoutB{})`。 [cutlass@e8ecfad7 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L113)

<a id="gate-2d6d588550b095d1"></a> `size<1>(TileShape{})` 必须等于 `size<0>(SmemLayoutB{})`。 [cutlass@f3fde583 第 113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L113)

<a id="gate-b3612ca68c7b5c45"></a> `size<1>(TileShape{})` 必须等于 `size<0>(SmemLayoutB{})`。 [cutlass@df18f5e4 第 114 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L114)

<a id="gate-b0c1616641f4f2ad"></a> `size<2>(TileShape{})` 必须等于 `size<1>(SmemLayoutA{})`。 [cutlass@e8ecfad7 第 110 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L110)

<a id="gate-3756d5db92b09091"></a> `size<2>(TileShape{})` 必须等于 `size<1>(SmemLayoutA{})`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L110)

<a id="gate-95f9d335c3d69afd"></a> `size<2>(TileShape{})` 必须等于 `size<1>(SmemLayoutA{})`。 [cutlass@df18f5e4 第 111 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L111)

<a id="gate-a58e3dd042caff92"></a> `size<2>(TileShape{})` 必须等于 `size<1>(SmemLayoutB{})`。 [cutlass@e8ecfad7 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L114)

<a id="gate-1b85ce44075ccc83"></a> `size<2>(TileShape{})` 必须等于 `size<1>(SmemLayoutB{})`。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L114)

<a id="gate-83c267b662a41624"></a> `size<2>(TileShape{})` 必须等于 `size<1>(SmemLayoutB{})`。 [cutlass@df18f5e4 第 115 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L115)

<a id="gate-091f73dfee017071"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L116)

<a id="gate-9eb1a27300910e85"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L116)

<a id="gate-d32aab59248ada9e"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 117 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L117)

<a id="gate-09888d4de58c0c91"></a> 同时满足：（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L117)

<a id="gate-6c45e414baa0cb50"></a> 同时满足：（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L117)

<a id="gate-34f2034f4995a7dc"></a> 同时满足：（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::GMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 118 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L118)

<a id="gate-a00c73e8404682f1"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L108)

<a id="gate-204b5be90ba7a5be"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L108)

<a id="gate-d3ed10658970e5d9"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@df18f5e4 第 109 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L109)

<a id="gate-87c616a129d98942"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L112)

<a id="gate-9aa876f1fbec45be"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L112)

<a id="gate-c1e60bd64d54df03"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@df18f5e4 第 113 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L113)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input · `::can_implement`

<a id="gate-386f2961b43212e3"></a> 当 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 611 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L611)

<a id="gate-3a2c85cef9304f23"></a> 当 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 615 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L615)

<a id="gate-ec07991d855db31f"></a> 当 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 611 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L611)

<a id="gate-6a94593434f29d8e"></a> 当 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 615 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L615)

<a id="gate-259d504ad56850ec"></a> 当 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 613 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L613)

<a id="gate-06ab90393361255f"></a> 当 `条件分支 (problem_shapes.is_host_problem_shape_available())，条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 617 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L617)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input · `::get_workspace_size`

<a id="gate-ef7dc75874566bbd"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 552 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L552)

<a id="gate-3c66c942943f72c5"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 552 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L552)

<a id="gate-d5757b1c5d14e341"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 554 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L554)

## sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input · `::load`

<a id="gate-14cd2bf8e302acb3"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 714 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L714)

<a id="gate-0fc81f2f33f28f1e"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 815 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L815)

<a id="gate-d4fe92b22234319d"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 819 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L819)

<a id="gate-1866ffc95038795b"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 714 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L714)

<a id="gate-017814bf3f8cfe72"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 815 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L815)

<a id="gate-41e240ad1051a41a"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 819 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L819)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
