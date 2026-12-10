# SM100 collective · 编译时的形状与类型条件（20）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_mma_warpspecialized_planar_complex · `CollectiveMma`

<a id="gate-933f16e4f5133e78"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L163)

<a id="gate-b8928105154caa15"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 160 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L160)

<a id="gate-36ee8924b4222cdb"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 171 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L171)

<a id="gate-9121a984b061c65e"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 168 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L168)

## sm100_mma_warpspecialized_planar_complex · `LoadParams::MmaParams::mma`

<a id="gate-a3b650b11341cf25"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 730 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L730)

<a id="gate-9f7d7867433dd1ee"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 727 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L727)

<a id="gate-12321c94ac12b994"></a> 同时满足：（`rank(FrgLayout{})` 必须等于 `4`）；（`size<3>(FrgLayout{})` 必须等于 `_2{}`）。 [cutlass@e8ecfad7 第 731 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L731)

<a id="gate-f70a01293440c077"></a> 同时满足：（`rank(FrgLayout{})` 必须等于 `4`）；（`size<3>(FrgLayout{})` 必须等于 `_2{}`）。 [hpc-ops@383b07ad 第 728 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L728)

## sm100_mma_warpspecialized_planar_complex · `LoadParams::MmaParams::mma_init`

<a id="gate-58e346065edfd7ab"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sA_real 的 mode 3 长度`。 [cutlass@e8ecfad7 第 628 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L628)

<a id="gate-b3d0825d81f91498"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sA_real 的 mode 3 长度`。 [hpc-ops@383b07ad 第 625 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L625)

<a id="gate-5672cbabd83f6b69"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sB_real 的 mode 3 长度`。 [cutlass@e8ecfad7 第 629 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L629)

<a id="gate-bae1d3b7ce388aa3"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sB_real 的 mode 3 长度`。 [hpc-ops@383b07ad 第 626 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L626)

## sm100_planar_complex_umma_builder · `CollectiveBuilder`

<a id="gate-dbae5ecb83809d58"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L78)

<a id="gate-faa3a7ebd1d26d80"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 78 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L78)

## sm100_simt_builder · `::sm100_make_simt_f32_tiled_mma`

<a id="gate-dcc9394bf1982aa0"></a> `WarpShape_M` 最大为 `CtaShape_M / 32`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L74)

<a id="gate-20e5236ac2887708"></a> `WarpShape_M` 最大为 `CtaShape_M / 32`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L74)

<a id="gate-377290396f1b86d6"></a> `WarpShape_M` 最大为 `CtaShape_M / 32`。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L74)

<a id="gate-61f2289065be9882"></a> `WarpShape_N` 最大为 `CtaShape_N / 16`。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L75)

<a id="gate-998ffd612752aaf5"></a> `WarpShape_N` 最大为 `CtaShape_N / 16`。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L75)

<a id="gate-f64eff83a2866dd0"></a> `WarpShape_N` 最大为 `CtaShape_N / 16`。 [cutlass@71275920 第 75 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L75)

## sm100_simt_builder · `CollectiveBuilder`

<a id="gate-47a73f551c5e19c3"></a> `size<2>(CtaShape_MNK{})` 必须等于 `16`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L130)

<a id="gate-d7b8221c0c83b3cb"></a> `size<2>(CtaShape_MNK{})` 必须等于 `16`。 [cutlass@f3fde583 第 127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L127)

<a id="gate-b5f45e5833b86e79"></a> `size<2>(CtaShape_MNK{})` 必须等于 `16`。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L130)

## sm100_sparse_mma_warpspecialized · `CollectiveMma`

<a id="gate-72ed36eae9963ea7"></a> `ElementA` 必须排除稀疏元素类型条件。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L163)

<a id="gate-118a21cbafa74a29"></a> `ElementA` 必须排除稀疏元素类型条件。 [hpc-ops@383b07ad 第 160 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L160)

<a id="gate-9a75c072bfe246e1"></a> `ElementA` 必须排除稀疏元素类型条件。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L160)

<a id="gate-835e7409bcc3a967"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L164)

<a id="gate-11e4302c7b1df311"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [hpc-ops@383b07ad 第 161 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L161)

<a id="gate-965e4df6bd28034c"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L161)

<a id="gate-ef78fc30eae246df"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 197 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L197)

<a id="gate-ec8e4326b1e4d16d"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 194 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L194)

<a id="gate-45916f19859db1d4"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 194 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L194)

<a id="gate-20295c7181bfa915"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L209)

<a id="gate-18485975aa2372d2"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 245 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L245)

<a id="gate-39bad4148b74569a"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 206 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L206)

<a id="gate-9116880d132bb2de"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 242 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L242)

<a id="gate-502915bde6b40aee"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L206)

<a id="gate-e6c53c0e5e99cf23"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomE{}))` 必须等于 `0`。 [cutlass@f3fde583 第 242 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L242)

<a id="gate-0beba45b5e48e11f"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L203)

<a id="gate-df33dfd0c4baddb0"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 200 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L200)

<a id="gate-36eab39b3dc46c70"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L200)

<a id="gate-c17c02508636da2b"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 198 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L198)

<a id="gate-50080159575b25d7"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 195 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L195)

<a id="gate-2b41d7a3b438eb3e"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L195)

<a id="gate-63ca03d3b7d35299"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L204)

<a id="gate-14f6f6a19ecb2c53"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 201 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L201)

<a id="gate-5726e41163fbd8e1"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L201)

<a id="gate-d269498dc43ac7ca"></a> 以下任选一项：（`UtccpReuseCnt` 必须等于 `1`）；（`UtccpReuseCnt` 必须等于 `2`）。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L191)

<a id="gate-5381cffc5d676bfc"></a> 以下任选一项：（`UtccpReuseCnt` 必须等于 `1`）；（`UtccpReuseCnt` 必须等于 `2`）。 [hpc-ops@383b07ad 第 188 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L188)

<a id="gate-9424469cf35cc9cd"></a> 以下任选一项：（`UtccpReuseCnt` 必须等于 `1`）；（`UtccpReuseCnt` 必须等于 `2`）。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L188)

<a id="gate-fcc1eefaad2fbfca"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L228)

<a id="gate-d6aa7739a006db1b"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 225 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L225)

<a id="gate-ef2610b72c9636a2"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 225 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L225)

<a id="gate-672c19460bfd5e79"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L199)

<a id="gate-9eadcea7a0bfbfa0"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 196 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L196)

<a id="gate-8b33947cfecfb833"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L196)

<a id="gate-1a218f33f2cc6dd2"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L205)

<a id="gate-c6dc62796841dc0e"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 202 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L202)

<a id="gate-a7c09c0955609102"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L202)

<a id="gate-f83f7083f55682eb"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L119)

<a id="gate-e032a2e8171d6460"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 116 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L116)

<a id="gate-3bced8aff50f949d"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L116)

<a id="gate-52cfbb61f909117a"></a> 同时满足：（`get<0,0>(MmaShapeA_MK{})` 必须等于 `128`）；（以下任选一项：（`get<2>(MmaShapeA_MK{})` 必须等于 `2`）；（`get<2>(MmaShapeA_MK{})` 必须等于 `4`））。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L127)

<a id="gate-3fa146b661f18a76"></a> 同时满足：（`get<0,0>(MmaShapeA_MK{})` 必须等于 `128`）；（以下任选一项：（`get<2>(MmaShapeA_MK{})` 必须等于 `2`）；（`get<2>(MmaShapeA_MK{})` 必须等于 `4`））。 [hpc-ops@383b07ad 第 124 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L124)

<a id="gate-eb6d7d5a9efcba89"></a> 同时满足：（`get<0,0>(MmaShapeA_MK{})` 必须等于 `128`）；（以下任选一项：（`get<2>(MmaShapeA_MK{})` 必须等于 `2`）；（`get<2>(MmaShapeA_MK{})` 必须等于 `4`））。 [cutlass@f3fde583 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L124)

<a id="gate-6eaa4b5f1650e7d5"></a> `ElementAMma` 必须满足稀疏元素类型条件。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L162)

<a id="gate-af7c1449476bf976"></a> `ElementAMma` 必须满足稀疏元素类型条件。 [hpc-ops@383b07ad 第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L159)

<a id="gate-609c7fce6d28f436"></a> `ElementAMma` 必须满足稀疏元素类型条件。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L159)

<a id="gate-b993cf2c34aaf2d2"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L196)

<a id="gate-d6cf47183cdec6ac"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 193 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L193)

<a id="gate-886ddfd12527cac2"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L193)

<a id="gate-2347766adfcb8c2a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 202 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L202)

<a id="gate-e6608b8e7a4b3213"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 199 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L199)

<a id="gate-accfb0a183c24683"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 199 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L199)

<a id="gate-f13a1fbfd8cddb45"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L208)

<a id="gate-89ebc71704e0a3ee"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 244 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L244)

<a id="gate-dd1a821417049c16"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 205 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L205)

<a id="gate-1a8a5a91d3ad40d7"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 241 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L241)

<a id="gate-03e58db1f83443cf"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@f3fde583 第 205 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L205)

<a id="gate-613c33b4ff39a474"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@f3fde583 第 241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L241)

## sm100_sparse_mma_warpspecialized · `LoadParams::MmaParams::mma`

<a id="gate-41a8a929c47a3208"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 851 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L851)

<a id="gate-e98d97e039446113"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 848 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L848)

<a id="gate-03f6d2ecc48fc02b"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 848 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L848)

<a id="gate-c2484fd8b8341dc6"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 852 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L852)

<a id="gate-ef2191d9314ed595"></a> `rank(FrgLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 849 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L849)

<a id="gate-43858703e00d8e9a"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 849 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L849)

## sm100_sparse_mma_warpspecialized · `LoadParams::MmaParams::mma_init`

<a id="gate-13e79be53af89213"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 722 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L722)

<a id="gate-f91e39c505d84888"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 719 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L719)

<a id="gate-c274a7f85118bdb3"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 719 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L719)

<a id="gate-4bea4bf91368ffb9"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 723 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L723)

<a id="gate-bbe83cedf01694d9"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 720 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L720)

<a id="gate-bfca1ceb5793ef60"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 720 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L720)

<a id="gate-46d906772ca73f45"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sE 的 mode 3 长度`。 [cutlass@e8ecfad7 第 724 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L724)

<a id="gate-3a284d3f1278b979"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sE 的 mode 3 长度`。 [hpc-ops@383b07ad 第 721 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L721)

<a id="gate-71b284fdcecdc015"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `sE 的 mode 3 长度`。 [cutlass@f3fde583 第 721 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L721)

## sm100_sparse_umma_builder · `::sm100_make_sparse_1sm_trivial_tiled_mma`

<a id="gate-87c096a8892ab428"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L128)

<a id="gate-b6252decc988ea31"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 128 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L128)

<a id="gate-a7bf686cbbeacd6d"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L126)

<a id="gate-cb388ab96e0c7159"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 128 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L128)

<a id="gate-746a48c98dbc59bc"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L132)

<a id="gate-9dc26928fac48f28"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 132 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L132)

<a id="gate-99c9520602f5b982"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@f3fde583 第 130 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L130)

<a id="gate-fc702c2df630dbb8"></a> 同时满足：（`N` 可被 `8` 整除）；（`N` 最大为 `256`）。 [cutlass@71275920 第 132 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L132)

<a id="gate-cddfcb9ffc03aa0d"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L135)

<a id="gate-03a84c550fd44b7c"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L141)

<a id="gate-c6336913c79d1aa0"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L135)

<a id="gate-34549c468280b353"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L141)

<a id="gate-6048e4c0ad5805e1"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L133)

<a id="gate-ae3a3b3a83e52726"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)，前项的 else 分支，条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::half_t> &#124;&#124; cute::is_same_v<ElementAMmaRaw, cutlass::bfloat16_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L139)

<a id="gate-ff9728ab29e32d6c"></a> 当 `条件分支 (cute::is_same_v<ElementAMmaRaw, cutlass::tfloat32_t>)` 生效时，`ElementAMmaRaw`、`ElementBMma` 必须满足“类型相同”。 [cutlass@71275920 第 135 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L135)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
