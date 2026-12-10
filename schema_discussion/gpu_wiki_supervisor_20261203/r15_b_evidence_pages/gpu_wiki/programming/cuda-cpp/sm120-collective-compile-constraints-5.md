# SM120 collective · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm120_blockscaled_sparse_mma_tma · `CollectiveMma`

<a id="gate-2a03f9943f09bee2"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@147f5673 第 227 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L227)

<a id="gate-397d2a4956505eab"></a> `GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@71275920 第 227 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L227)

<a id="gate-9fd96de3e6398ede"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L229)

<a id="gate-4c4f73b5f8c5eb00"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@f3fde583 第 228 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L228)

<a id="gate-dd7afd8865b058f6"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@147f5673 第 229 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L229)

<a id="gate-d5727b2613fa2134"></a> `GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”。 [cutlass@71275920 第 229 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L229)

<a id="gate-bb43df03b9f674f5"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L126)

<a id="gate-72ff3923a6ec002a"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L125)

<a id="gate-d7bdb55011262a41"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@147f5673 第 126 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L126)

<a id="gate-0f12bd1ba1bdd7e5"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@71275920 第 126 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L126)

<a id="gate-4f90c77ec374e302"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L192)

<a id="gate-ffc74c23ceefa9e0"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L191)

<a id="gate-3baf2b92ec0c35e1"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@147f5673 第 192 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L192)

<a id="gate-5efde6191e846664"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@71275920 第 192 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L192)

<a id="gate-fcba3490c004831f"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L194)

<a id="gate-8a3fc2d7d94238d0"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@f3fde583 第 193 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L193)

<a id="gate-ee5b16bd82790264"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@147f5673 第 194 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L194)

<a id="gate-e53ab95d8191c0fc"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@71275920 第 194 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L194)

<a id="gate-7b99e983719d6b9e"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L184)

<a id="gate-5205ba898d2da46f"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L183)

<a id="gate-5feb4be158355b39"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@147f5673 第 184 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L184)

<a id="gate-84a3871c098cd7c7"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@71275920 第 184 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L184)

<a id="gate-a9e74fc98cf1ac2d"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 188 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L188)

<a id="gate-a08777b0c3fc12ae"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 187 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L187)

<a id="gate-44e8826a86970da0"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@147f5673 第 188 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L188)

<a id="gate-9188f71e0565da89"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@71275920 第 188 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L188)

<a id="gate-78fa0ca25e65a595"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 282 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L282)

<a id="gate-f91c31b79f84fcf9"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@f3fde583 第 281 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L281)

<a id="gate-d0a22130838aa415"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@147f5673 第 282 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L282)

<a id="gate-92c22fc400d9ecea"></a> `rank(SmemLayoutAtomE{})` 必须等于 `2`。 [cutlass@71275920 第 282 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L282)

<a id="gate-4eec13b5108e06a9"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L219)

<a id="gate-48d790f146e3e705"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@f3fde583 第 218 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L218)

<a id="gate-6adca12fafba51f1"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@147f5673 第 219 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L219)

<a id="gate-1305e22345fe05cc"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@71275920 第 219 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L219)

<a id="gate-8702e6937022a278"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L220)

<a id="gate-6302fcd9dfe73087"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@f3fde583 第 219 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L219)

<a id="gate-c528d8460ae13a1e"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@147f5673 第 220 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L220)

<a id="gate-753edf3fd046f0a7"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@71275920 第 220 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L220)

## sm120_blockwise_mma_builder · `CollectiveBuilder`

<a id="gate-89a11b86dea3e586"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L151)

<a id="gate-83efc3dd038ab840"></a> 同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L151)

<a id="gate-f14d5693a4cb3f2e"></a> `UseF8f6f4` 必须为真。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L178)

<a id="gate-34db1e50bfe97371"></a> `UseF8f6f4` 必须为真。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L178)

<a id="gate-888100883f0e7452"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L142)

<a id="gate-e30aaa8b00b034c4"></a> 同时满足：（`depth(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `2`）；（`depth(remove_pointer_t<GmemLayoutSFBTag>{})` 必须等于 `2`）。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L142)

<a id="gate-40fb0dd288733845"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L135)

<a id="gate-69c6db7fb33fa97a"></a> `ClusterShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L135)

<a id="gate-7caa6f3abd2cb5c8"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L134)

<a id="gate-266e7e4abb0d3190"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L134)

<a id="gate-a012a1b7e8ee71f7"></a> `size<0>(TileShape_MNK{})` 可被 `ScaleGranularityM` 整除。 [cutlass@e8ecfad7 第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L199)

<a id="gate-f37d1a232d820dc0"></a> `size<0>(TileShape_MNK{})` 可被 `ScaleGranularityM` 整除。 [cutlass@f3fde583 第 199 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L199)

<a id="gate-4b9b9fc24fb28727"></a> `size<1, 0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1, 0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@e8ecfad7 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L145)

<a id="gate-d1d177f104e1c71c"></a> `size<1, 0>(remove_pointer_t<GmemLayoutSFATag>{})` 必须等于 `size<1, 0>(remove_pointer_t<GmemLayoutSFBTag>{})`。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L145)

<a id="gate-87090b2de496f95b"></a> `size<1>(TileShape_MNK{})` 可被 `ScaleGranularityN` 整除。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L200)

<a id="gate-ac3486a6738743c6"></a> `size<1>(TileShape_MNK{})` 可被 `ScaleGranularityN` 整除。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L200)

<a id="gate-81e0e87b0b0c09de"></a> `size<2>(TileShape_MNK{})` 必须等于 `ScaleGranularityK`。 [cutlass@e8ecfad7 第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L201)

<a id="gate-462f363dfc26057b"></a> `size<2>(TileShape_MNK{})` 必须等于 `ScaleGranularityK`。 [cutlass@f3fde583 第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L201)

## sm120_common · `::sm120_rr_smem_selector`

<a id="gate-9f550fdac661997f"></a> 当 `条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_common.inl#L141)

<a id="gate-4eb7d212ddac1974"></a> 当 `条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 116 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_common.inl#L116)

<a id="gate-6a75b07c1ba9eeb8"></a> 当 `条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW128_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW64_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW32_Atom<ElementType>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_INTER_Atom<ElementType>{}) == 0)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_common.inl#L116)

<a id="gate-19cb67105f4873dd"></a> `cutlass::sizeof_bits<ElementType>::value` 最大为 `8`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_common.inl#L126)

<a id="gate-e369cbee09ac67a1"></a> `cutlass::sizeof_bits<ElementType>::value` 最大为 `8`。 [hpc-ops@383b07ad 第 101 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_common.inl#L101)

<a id="gate-5ec17f0f6444fd0e"></a> `cutlass::sizeof_bits<ElementType>::value` 最大为 `8`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_common.inl#L101)

## sm120_common · `::sm120_rr_smem_selector_sparse`

<a id="gate-105a91152b12203f"></a> 当 `条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_common.inl#L164)

<a id="gate-b4805c862d12993c"></a> 当 `条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 139 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_common.inl#L139)

<a id="gate-a8ee5dc6e85782f5"></a> 当 `条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW128_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW64_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_SW32_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支，条件分支 (MajorSize{} % size<1>(UMMA::Layout_K_INTER_SpAtom<ElementType, Sparsity{}>{}) == 0)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_common.inl#L139)

<a id="gate-bd9cf2faeb1ecef4"></a> `cutlass::sizeof_bits<ElementType>::value` 最大为 `8`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_common.inl#L149)

<a id="gate-13730709fd29e0f4"></a> `cutlass::sizeof_bits<ElementType>::value` 最大为 `8`。 [hpc-ops@383b07ad 第 124 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_common.inl#L124)

<a id="gate-774166749d841f0f"></a> `cutlass::sizeof_bits<ElementType>::value` 最大为 `8`。 [cutlass@f3fde583 第 124 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_common.inl#L124)

## sm120_common · `::sm120_tile_n_permute_selector`

<a id="gate-d45dbb718f0d0b87"></a> 以下任选一项：（`SFVectorSize` 必须等于 `16`）；（`SFVectorSize` 必须等于 `32`）。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_common.inl#L172)

<a id="gate-fada8a92d7a89daf"></a> 当 `条件分支 (SFVectorSize == 16)，前项的 else 分支，条件分支 (SFVectorSize == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 157 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_common.inl#L157)

<a id="gate-811c2ee4a51db538"></a> 当 `条件分支 (SFVectorSize == 16)，前项的 else 分支，条件分支 (SFVectorSize == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 157 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_common.inl#L157)

<a id="gate-a4a69d1aa8702cd0"></a> 当 `条件分支 (TileShapeN >= 32)，前项的 else 分支，条件分支 (TileShapeN == 16)，前项的 else 分支，条件分支 (TileShapeN == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_common.inl#L184)

## sm120_mma_array_tma · `::mma`

<a id="gate-4a96172370766a86"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 497 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L497)

<a id="gate-d8c32f6f3c22738d"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 498 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L498)

<a id="gate-d12cb70d66f48fcc"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 466 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L466)

<a id="gate-50eb8ed0c07a1f8a"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 493 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L493)

<a id="gate-bd96c48a6aaec5dc"></a> `B 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 494 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L494)

<a id="gate-5f9f0f393976e1f6"></a> `A 的消费分片的 mode 1 长度` 必须等于 `tCrA_copy_view 的 mode 1 长度`。 [cutlass@e8ecfad7 第 491 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L491)

<a id="gate-a7f101baf6732da4"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 492 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L492)

<a id="gate-7c80b255fbe2282e"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 495 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L495)

<a id="gate-d4ab329ed3654a1e"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@e8ecfad7 第 496 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L496)

## sm120_mma_array_tma · `CollectiveMma`

<a id="gate-6fb3e0f9d8053815"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L133)

<a id="gate-c04ed100b14e9d84"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L137)

<a id="gate-002d9b556fda9b28"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L134)

<a id="gate-9f8a965be64442df"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L138)

<a id="gate-ee89955a93024074"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L156)

<a id="gate-f9eb2d9338db2b09"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 161 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L161)

<a id="gate-2f533f0c9b81f35c"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L163)

<a id="gate-a55cd2f01e81ba26"></a> `SmemCopyAtomA` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L140)

<a id="gate-c43320d211ddc28c"></a> `SmemCopyAtomB` 必须排除void 类型条件。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L142)

<a id="gate-5bc4924c0e53244f"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L132)

<a id="gate-75e3bdf051a9903e"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L136)

<a id="gate-87bfe7873d6b94d3"></a> `rank(SmemLayoutA{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L154)

<a id="gate-c113f41254b552e3"></a> `rank(SmemLayoutB{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 155 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L155)

## sm120_mma_array_tma_blockwise_scaling · `::mma`

<a id="gate-f47c95bb0bbde47d"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 712 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L712)

<a id="gate-8fd284dff1cddd66"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 693 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L693)

<a id="gate-889c164240ed9849"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 693 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L693)

<a id="gate-74f111bd04cb34a4"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 2 长度`。 [cutlass@b46b16d0 第 712 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L712)

<a id="gate-5c512703c4258dc0"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@e8ecfad7 第 713 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L713)

<a id="gate-defef67de4711e55"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [hpc-ops@383b07ad 第 694 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L694)

<a id="gate-73a76261f8867b1d"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@f3fde583 第 694 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L694)

<a id="gate-7e9a3cca91cbee16"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 2 长度`。 [cutlass@b46b16d0 第 713 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L713)

<a id="gate-be86b695dcdf95d7"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 651 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L651)

<a id="gate-69a25e33896c34eb"></a> `FrgTensorC` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 632 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L632)

<a id="gate-8e87114b121a9404"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 632 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L632)

<a id="gate-16ae8a19958271b1"></a> `FrgTensorC` 必须满足寄存器存储条件。 [cutlass@b46b16d0 第 651 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L651)

<a id="gate-55abe3c8cb0278a3"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@e8ecfad7 第 708 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L708)

<a id="gate-cacb08452cb53c9d"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [hpc-ops@383b07ad 第 689 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L689)

<a id="gate-f3de0500d3c65e8b"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@f3fde583 第 689 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L689)

<a id="gate-6f733bc0c91b7dfb"></a> `A 的寄存器分片的 mode 1 长度` 必须等于 `累加器视图的 mode 1 长度`。 [cutlass@b46b16d0 第 708 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L708)

[返回SM120 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
