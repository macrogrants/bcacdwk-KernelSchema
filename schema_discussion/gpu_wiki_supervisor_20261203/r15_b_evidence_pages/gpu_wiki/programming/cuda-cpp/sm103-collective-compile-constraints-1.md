# SM103 collective · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm103_blockscaled_mma_array_warpspecialized · `::mma`

<a id="gate-1db35f96c442d6ec"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1223)

<a id="gate-d7e32ff5786371ec"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1220 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1220)

<a id="gate-a3b9724b068005ce"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1220)

<a id="gate-8caca4118c242bf4"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1224)

<a id="gate-f9ce963f5b72559e"></a> `rank(FrgLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 1221 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1221)

<a id="gate-f415c47ffad09fb9"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 1221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1221)

## sm103_blockscaled_mma_array_warpspecialized · `::mma_init`

<a id="gate-a0728088bd6a5858"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 881 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L881)

<a id="gate-800c106ab292c99d"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 878 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L878)

<a id="gate-46272d2ea0c42132"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 878 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L878)

<a id="gate-b07eb4d86947d251"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 882 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L882)

<a id="gate-bfd0dc3d272a470c"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 879 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L879)

<a id="gate-bca58bf43fee36f0"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 879 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L879)

## sm103_blockscaled_mma_array_warpspecialized · `CollectiveMma`

<a id="gate-a826540214e932ae"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L180)

<a id="gate-1dd05ed6000b6239"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [hpc-ops@383b07ad 第 177 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L177)

<a id="gate-befe89da61c4a85e"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L177)

<a id="gate-65a1e225ecffbf7c"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L262)

<a id="gate-7e6e5dcbe26d0ee5"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 259 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L259)

<a id="gate-33b626f52e11a197"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 259 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L259)

<a id="gate-5a119d17ac45fdf7"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L165)

<a id="gate-ade3a447a4fb3b02"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 162 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L162)

<a id="gate-aae104addcfc2326"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L162)

<a id="gate-b077c2e5dcc84b5d"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L223)

<a id="gate-b04405c6e5adfc2d"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 220 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L220)

<a id="gate-c772ef7e6ef76d8b"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L220)

<a id="gate-6843642279a796e9"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L226)

<a id="gate-01aa67c73de17d6d"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 223 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L223)

<a id="gate-ee774fa69e23ba26"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L223)

<a id="gate-ac630bd542d9fcde"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L136)

<a id="gate-adf63c06754f9a90"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L133)

<a id="gate-d43a7adb5beb5d9d"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L133)

<a id="gate-a1bca62013a9f585"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L140)

<a id="gate-513656f41a67891f"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [hpc-ops@383b07ad 第 137 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L137)

<a id="gate-5f6a733a388a3336"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L137)

## sm103_blockscaled_mma_warpspecialized · `::mma`

<a id="gate-40fdc97b52da0523"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1081 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1081)

<a id="gate-d194ce156fab7f3d"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1078 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1078)

<a id="gate-9a34a34581498e9f"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1078 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1078)

<a id="gate-6788fabac92a0a01"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1082 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1082)

<a id="gate-d474341899f1b8c7"></a> `rank(FrgLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 1079 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1079)

<a id="gate-33ef31c74006474e"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 1079 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1079)

## sm103_blockscaled_mma_warpspecialized · `::mma_init`

<a id="gate-8b1d6668956def4a"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 751 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L751)

<a id="gate-2e84335fb5ba6bc5"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 748 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L748)

<a id="gate-27f92f680264828d"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 748 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L748)

<a id="gate-2c918b3ef4582154"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 752 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L752)

<a id="gate-d32456932f85f342"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 749 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L749)

<a id="gate-56d6f9d8d4560a1b"></a> `Int<DispatchPolicy::LoadABPipelineStageCount>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 749 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L749)

## sm103_blockscaled_mma_warpspecialized · `CollectiveMma`

<a id="gate-76072a8dcaba8855"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 179 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L179)

<a id="gate-9773502ae43d8c23"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [hpc-ops@383b07ad 第 176 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L176)

<a id="gate-0e54b3adc74c0431"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 176 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L176)

<a id="gate-3517f7b468bad0bc"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 260 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L260)

<a id="gate-9ced0085e05dea1d"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 257 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L257)

<a id="gate-ba7c93bc43ad14eb"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 257 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L257)

<a id="gate-e3fbb28627139a52"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L165)

<a id="gate-91636da5921d9b46"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 162 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L162)

<a id="gate-2c05149889c5c344"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L162)

<a id="gate-d9aa4e105f603950"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L221)

<a id="gate-fbdcc1b144a58dc2"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 218 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L218)

<a id="gate-dafaf2f2535a9c07"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L218)

<a id="gate-ecc9641ee91cbb5e"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L224)

<a id="gate-5142205481cd0933"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 221 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L221)

<a id="gate-8d30fba3f4f167dd"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L221)

<a id="gate-c701f5ca2b99a9f4"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L136)

<a id="gate-0516ea8617326db7"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L133)

<a id="gate-75c830805a1ab6ff"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L133)

<a id="gate-c02879619a827f24"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L140)

<a id="gate-322a78db46da29a7"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [hpc-ops@383b07ad 第 137 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L137)

<a id="gate-26c65bc8c90a1164"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L137)

## sm103_blockscaled_umma_builder · `::sm103_make_blockscaled_1sm_tiled_mma`

<a id="gate-cab37ed58adf1cee"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L106)

<a id="gate-74f62ef3356175e1"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 106 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L106)

<a id="gate-37bde382ffc3614b"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L106)

<a id="gate-9e1fcc397b6b2a31"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L106)

<a id="gate-f0e90133a11051c5"></a> 同时满足：（`N` 可被 `64` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L109)

<a id="gate-e8fc81eb9685a6b8"></a> 同时满足：（`N` 可被 `64` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 109 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L109)

<a id="gate-e0eafab3707eac2c"></a> 同时满足：（`N` 可被 `64` 整除）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L109)

<a id="gate-cf0e872cea6b768b"></a> 同时满足：（`N` 可被 `64` 整除）；（`N` 最大为 `256`）。 [cutlass@71275920 第 109 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L109)

<a id="gate-0ab69e6fddddd20d"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::float_e2m1_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::type_erased_dynamic_float4_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L117)

<a id="gate-cf31d26c4cccea06"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::float_e2m1_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::type_erased_dynamic_float4_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 117 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L117)

<a id="gate-1e77c1c2985c2002"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::float_e2m1_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::type_erased_dynamic_float4_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L117)

<a id="gate-24181d1b7c2ca5ba"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::float_e2m1_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::type_erased_dynamic_float4_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 117 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L117)

## sm103_blockscaled_umma_builder · `::sm103_make_blockscaled_2sm_tiled_mma`

<a id="gate-efba8faef57eb048"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L138)

<a id="gate-8db6ed766cc38e87"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 138 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L138)

<a id="gate-a893b8ce4b1b9fcf"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@f3fde583 第 138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L138)

<a id="gate-9e866dfe72b14472"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 138 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L138)

<a id="gate-b8aeb4323149d9b9"></a> 同时满足：（`N` 可被 `64` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L141)

<a id="gate-419de91ddfdd3609"></a> 同时满足：（`N` 可被 `64` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L141)

<a id="gate-96c59c74490806dd"></a> 同时满足：（`N` 可被 `64` 整除）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L141)

<a id="gate-1fd5873df2f23eaa"></a> 同时满足：（`N` 可被 `64` 整除）；（`N` 最大为 `256`）。 [cutlass@71275920 第 141 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L141)

<a id="gate-b121a10cb70d82c8"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::float_e2m1_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::type_erased_dynamic_float4_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L149)

<a id="gate-75be2f620eb989aa"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::float_e2m1_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::type_erased_dynamic_float4_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 149 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L149)

<a id="gate-fb8c7f84f78f70a1"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::float_e2m1_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::type_erased_dynamic_float4_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L149)

<a id="gate-80fb1415e3bfc58e"></a> 当 `条件分支 (cute::is_same_v<ElementAMma, cutlass::float_e2m1_t> &#124;&#124; cute::is_same_v<ElementAMma, cutlass::type_erased_dynamic_float4_t>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 149 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L149)

## sm103_blockscaled_umma_builder · `::sm103_make_blockscaled_tiled_mma`

<a id="gate-26102ddffb1b149c"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_same_v<BuilderScheduleTag, KernelScheduleAuto>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L192)

<a id="gate-14d7bf17257942d9"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_same_v<BuilderScheduleTag, KernelScheduleAuto>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 192 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L192)

<a id="gate-a350f3cbc4cf0a35"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_same_v<BuilderScheduleTag, KernelScheduleAuto>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L192)

<a id="gate-7036b19b5cec58f4"></a> 当 `条件分支 (cute::is_base_of_v<KernelSchedule2Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_base_of_v<KernelSchedule1Sm, BuilderScheduleTag>)，前项的 else 分支，条件分支 (cute::is_same_v<BuilderScheduleTag, KernelScheduleAuto>)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 192 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L192)

## sm103_blockscaled_umma_builder · `CollectiveBuilder`

<a id="gate-d2a4798bb77f6d20"></a> 以下任选一项：（`ElementSF`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSF`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L377)

<a id="gate-e1d4e9a60ad8fa05"></a> 以下任选一项：（`ElementSF`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSF`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 377 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L377)

<a id="gate-41cfa1cb927886d3"></a> 以下任选一项：（`ElementSF`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSF`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 374 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L374)

<a id="gate-f12a06b599a6cc35"></a> 以下任选一项：（`ElementSF`、`cutlass::float_ue8m0_t` 必须满足“类型相同”）；（`ElementSF`、`cutlass::float_ue4m3_t` 必须满足“类型相同”）。 [cutlass@71275920 第 377 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L377)

<a id="gate-a6cbc87aed566a3f"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 367 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L367)

<a id="gate-9e36e61888945a13"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 367 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L367)

<a id="gate-2d5f4614ab256d01"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 364 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L364)

<a id="gate-68d756e8295f3e87"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 367 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L367)

<a id="gate-b04122de5fd0a2d1"></a> `ElementPairA` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 364 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L364)

<a id="gate-482a5843eb9991de"></a> `ElementPairA` 必须满足元组类型条件。 [hpc-ops@383b07ad 第 364 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L364)

<a id="gate-d1d687d6e9197799"></a> `ElementPairA` 必须满足元组类型条件。 [cutlass@f3fde583 第 361 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L361)

<a id="gate-d0e75ab4979a6137"></a> `ElementPairA` 必须满足元组类型条件。 [cutlass@71275920 第 364 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L364)

<a id="gate-95409942863619b9"></a> `ElementPairB` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 365 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L365)

<a id="gate-b4ef72bc45301981"></a> `ElementPairB` 必须满足元组类型条件。 [hpc-ops@383b07ad 第 365 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L365)

<a id="gate-ca03e8c64a05ddec"></a> `ElementPairB` 必须满足元组类型条件。 [cutlass@f3fde583 第 362 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L362)

<a id="gate-293a25061f0f9075"></a> `ElementPairB` 必须满足元组类型条件。 [cutlass@71275920 第 365 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L365)

[返回SM103 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-7b6b79958)
