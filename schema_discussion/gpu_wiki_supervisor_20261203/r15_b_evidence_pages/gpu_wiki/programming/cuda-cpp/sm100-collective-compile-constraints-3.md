# SM100 collective · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized · `CollectiveMma`

<a id="gate-62a7d7a224caed10"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 158 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L158)

<a id="gate-f2ebecb4378c02eb"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@f3fde583 第 158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L158)

<a id="gate-a11029576100abfa"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@71275920 第 158 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L158)

<a id="gate-79c51b2bcf51a219"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@b46b16d0 第 161 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="gate-75af6ea78174508e"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 215 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L215)

<a id="gate-e37d09ce6017e99c"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 214 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="gate-4cc530cfeb10a8c2"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="gate-40c870f275175c74"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@71275920 第 214 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="gate-3a2324095f96eeff"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@b46b16d0 第 217 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L217)

<a id="gate-b8e9c80d74e9aed2"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L221)

<a id="gate-4c40c3c814bc9b0f"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 220 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L220)

<a id="gate-9a439b0c5cfb06f0"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L220)

<a id="gate-d8a00145486ca96e"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@71275920 第 220 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L220)

<a id="gate-bc000a97a9b522dd"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@b46b16d0 第 223 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L223)

<a id="gate-5afb408ff9100ad4"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L123)

<a id="gate-71d28f6812cb2677"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 125 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L125)

<a id="gate-5614dcd6e2ae32d8"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L125)

<a id="gate-bb7402e103c8e597"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@71275920 第 125 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L125)

<a id="gate-12b1500dbbb24a53"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@b46b16d0 第 128 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L128)

<a id="gate-549def25bfe21e92"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L212)

<a id="gate-cedf6fa55b3dedff"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 211 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L211)

<a id="gate-046401b125a483fb"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L211)

<a id="gate-8796676692833da8"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@71275920 第 211 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L211)

<a id="gate-a87a3baf2a7234fa"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@b46b16d0 第 214 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="gate-1fd5c3a07972ec26"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L218)

<a id="gate-52dbedc33b9ad538"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 217 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L217)

<a id="gate-86554e3370e3b658"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 217 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L217)

<a id="gate-2a8122996813a9cc"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@71275920 第 217 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L217)

<a id="gate-752ca85af2db7b52"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@b46b16d0 第 220 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L220)

<a id="gate-19508cbe7c85fdc1"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L137)

<a id="gate-64d3bd38f87fdaa5"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [hpc-ops@383b07ad 第 136 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L136)

<a id="gate-6aa0630a32a14a0c"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L136)

<a id="gate-db0910a5061fffbc"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@71275920 第 136 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L136)

<a id="gate-1e85c4ebbc72536f"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@b46b16d0 第 139 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L139)

<a id="gate-1f2996ba1631e43a"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 105 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L105)

<a id="gate-b7d6c46b0cf98289"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@f3fde583 第 105 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L105)

<a id="gate-b3b1e35c2130cd06"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@71275920 第 105 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L105)

<a id="gate-5535b9375e1ba8ba"></a> `size(AtomThrShapeMNK{})` 必须等于 `1`。 [cutlass@b46b16d0 第 107 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L107)

<a id="gate-15fe9e312bff46c6"></a> `size(ClusterShape{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 106 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L106)

<a id="gate-149b4d928f7048dc"></a> `size(ClusterShape{})` 必须等于 `1`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L106)

<a id="gate-78af5ff349fdc73e"></a> `size(ClusterShape{})` 必须等于 `1`。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L106)

<a id="gate-2a97fba6c8ca2e4d"></a> `size(ClusterShape{})` 必须等于 `1`。 [cutlass@b46b16d0 第 108 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L108)

<a id="gate-7717f5c5e33245f8"></a> `size(typename TiledMma::AtomThrID{})` 必须等于 `1`。 [hpc-ops@383b07ad 第 108 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L108)

<a id="gate-c6557578c419d364"></a> `size(typename TiledMma::AtomThrID{})` 必须等于 `1`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L108)

<a id="gate-c784760dc6a8d508"></a> `size(typename TiledMma::AtomThrID{})` 必须等于 `1`。 [cutlass@71275920 第 108 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L108)

<a id="gate-eb07e5b0e5289ead"></a> `size(typename TiledMma::AtomThrID{})` 必须等于 `1`。 [cutlass@b46b16d0 第 110 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L110)

## sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized · `Params`

<a id="gate-ef6ff47db1e2b7de"></a> `ClusterShape` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 321 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L321)

## sm100_blockscaled_mma_warpspecialized · `CollectiveMma`

<a id="gate-3592fe95479455f0"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 169 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L169)

<a id="gate-01e64a3f8211d696"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [hpc-ops@383b07ad 第 166 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L166)

<a id="gate-03ef548bdeb05df8"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L166)

<a id="gate-a8d0702fbfd54cdb"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@147f5673 第 166 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L166)

<a id="gate-4d163eb234a6de3f"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@df18f5e4 第 168 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L168)

<a id="gate-f640109401fe5c4f"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L206)

<a id="gate-736ab1df0c01a1e4"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 203 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L203)

<a id="gate-6b68f8fac175d886"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 203 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L203)

<a id="gate-0eef2360f10f16cf"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@147f5673 第 203 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L203)

<a id="gate-04b2def099e0048a"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 205 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L205)

<a id="gate-bfd9bf67ae67fb2a"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L212)

<a id="gate-5d1eff4b220687e9"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 209 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L209)

<a id="gate-a7587026f23aed2c"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 209 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L209)

<a id="gate-34975708489bc3ee"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@147f5673 第 209 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L209)

<a id="gate-f961da4a7e94139b"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L211)

<a id="gate-18617a14e1d0fa27"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L207)

<a id="gate-25b3b5a50512c7e0"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 204 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L204)

<a id="gate-2217da66819421f0"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 204 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L204)

<a id="gate-a017a8a18e37d060"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@147f5673 第 204 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L204)

<a id="gate-61b2965ab4a62f6a"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 206 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L206)

<a id="gate-f65088a72f950d71"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L213)

<a id="gate-19de9b4c2404a892"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 210 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L210)

<a id="gate-0629def578bbdc72"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L210)

<a id="gate-17fcb4c10781f10e"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@147f5673 第 210 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L210)

<a id="gate-670c962e9be9b597"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 212 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L212)

<a id="gate-e550b76706945012"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 241 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L241)

<a id="gate-0649921a979b0a1b"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 238 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L238)

<a id="gate-f566ce6bdfa483db"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 238 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L238)

<a id="gate-e6510ba9fee159d5"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 238 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L238)

<a id="gate-9a68a9776f685711"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 240 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L240)

<a id="gate-5b6921eace39ba19"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L156)

<a id="gate-0bd13b8f8e8a27ac"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 153 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L153)

<a id="gate-78feb974876dbd63"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L153)

<a id="gate-202602ec31a25339"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@147f5673 第 153 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L153)

<a id="gate-2c585aa3a29f3e50"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 154 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L154)

<a id="gate-0f693bc68e884373"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L208)

<a id="gate-5ac3f70b45ff5ee5"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 205 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L205)

<a id="gate-e5098a4858ea3f25"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L205)

<a id="gate-b589ba8d105bae8b"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@147f5673 第 205 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L205)

<a id="gate-0a4dc1347f676fd5"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@df18f5e4 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L207)

<a id="gate-85b8a5a9a775e809"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 214 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L214)

<a id="gate-8bf2b13c499ffec1"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 211 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L211)

<a id="gate-227e2a7711637924"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L211)

<a id="gate-66303686069f8891"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@147f5673 第 211 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L211)

<a id="gate-53644fcfcc578c86"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@df18f5e4 第 213 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L213)

<a id="gate-e5b7711cdee55870"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 124 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L124)

<a id="gate-0189b1e8928a7747"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 121 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L121)

<a id="gate-3a7c960a059f4ec7"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L121)

<a id="gate-64549b5df44b60d5"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@147f5673 第 121 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L121)

<a id="gate-28cbcd735e298e16"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@df18f5e4 第 124 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L124)

<a id="gate-16210067625743d5"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L205)

<a id="gate-9cc6244c279193c0"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 202 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L202)

<a id="gate-ee9ad294f7a56053"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L202)

<a id="gate-b583e568001bfdb4"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@147f5673 第 202 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L202)

<a id="gate-ee9d38663ba74098"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 204 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L204)

<a id="gate-f73b58eeb1d0e248"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L211)

<a id="gate-1013cdcc0702cb0c"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 208 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L208)

<a id="gate-40419025ee5d8955"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L208)

<a id="gate-bc41bbee1687c962"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@147f5673 第 208 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L208)

<a id="gate-d1e0a01d41bc66e9"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 210 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L210)

<a id="gate-3e629cf1a8ac25eb"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@df18f5e4 第 128 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L128)

<a id="gate-cd6636ba839818f0"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L128)

<a id="gate-d6236cc078c90c60"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [hpc-ops@383b07ad 第 125 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L125)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
