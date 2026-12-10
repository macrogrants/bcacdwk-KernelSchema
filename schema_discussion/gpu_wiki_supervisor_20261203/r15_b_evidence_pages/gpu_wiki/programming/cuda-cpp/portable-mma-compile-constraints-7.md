# PORTABLE mma · 编译时的形状与类型条件（7）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_atom · `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_A`

<a id="gate-545c862578360bd0"></a> `atensor 的秩` 最小为 `Int<3>{}`。 [cutlass@e8ecfad7 第 151 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L151)

<a id="gate-37d754791944bcd1"></a> `atensor 的秩` 最小为 `Int<3>{}`。 [cutlass@71275920 第 151 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L151)

<a id="gate-0977194e6f57a1a3"></a> `atensor 的 mode 0 长度` 必须等于 `size<1>(LayoutA_TV{})`。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L152)

<a id="gate-0d3ad2b8804cca24"></a> `atensor 的 mode 0 长度` 必须等于 `size<1>(LayoutA_TV{})`。 [cutlass@71275920 第 152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L152)

## mma_atom · `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_B`

<a id="gate-76352b849b0e178c"></a> 当 `条件分支 (has_dereference<FrgTypeB>::value)` 生效时，以下任选一项：（`ValTypeB`、`typename remove_cvref_t<BTensor>::value_type` 必须满足“类型相同”）；（同时满足：（`sizeof_bits_v<typename remove_cvref_t<BTensor>::value_type>` 必须等于 `8`）；（以下任选一项：（`sizeof_bits_v<ValTypeB>` 必须等于 `8`）；（`sizeof_bits_v<ValTypeB>` 必须等于 `6`）；（`sizeof_bits_v<ValTypeB>` 必须等于 `4`）））。 [cutlass@e8ecfad7 第 182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L182)

<a id="gate-5f489463dd555777"></a> 当 `条件分支 (has_dereference<FrgTypeB>::value)` 生效时，以下任选一项：（`ValTypeB`、`typename remove_cvref_t<BTensor>::value_type` 必须满足“类型相同”）；（同时满足：（`sizeof_bits_v<typename remove_cvref_t<BTensor>::value_type>` 必须等于 `8`）；（以下任选一项：（`sizeof_bits_v<ValTypeB>` 必须等于 `8`）；（`sizeof_bits_v<ValTypeB>` 必须等于 `6`）；（`sizeof_bits_v<ValTypeB>` 必须等于 `4`）））。 [cutlass@71275920 第 182 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L182)

<a id="gate-bf44c48c67a6f9ce"></a> `btensor 的秩` 最小为 `Int<3>{}`。 [cutlass@e8ecfad7 第 177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L177)

<a id="gate-3a649659d247b72f"></a> `btensor 的秩` 最小为 `Int<3>{}`。 [cutlass@71275920 第 177 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L177)

<a id="gate-59a6f7ea1413e305"></a> `btensor 的 mode 0 长度` 必须等于 `size<1>(LayoutB_TV{})`。 [cutlass@e8ecfad7 第 178 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L178)

<a id="gate-4464e4b5497cd386"></a> `btensor 的 mode 0 长度` 必须等于 `size<1>(LayoutB_TV{})`。 [cutlass@71275920 第 178 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L178)

## mma_atom · `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_C`

<a id="gate-a020fb2a90693fca"></a> `ctensor 的秩` 最小为 `Int<3>{}`。 [cutlass@e8ecfad7 第 135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L135)

<a id="gate-78fb7573d2ab707b"></a> `ctensor 的秩` 最小为 `Int<3>{}`。 [cutlass@71275920 第 135 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L135)

<a id="gate-efe88a3b66036c5c"></a> `ctensor 的 mode 0 长度` 必须等于 `size<1>(LayoutC_TV{})`。 [cutlass@e8ecfad7 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L136)

<a id="gate-17998ed7078fff81"></a> `ctensor 的 mode 0 长度` 必须等于 `size<1>(LayoutC_TV{})`。 [cutlass@71275920 第 136 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L136)

## mma_atom · `TiledMMA`

<a id="gate-c6c2c8ba2e42a4eb"></a> `PermutationMNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L223)

<a id="gate-c00f8244b9e287e7"></a> `PermutationMNK` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 223 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L223)

<a id="gate-13bb50398813f171"></a> `PermutationMNK` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L222)

<a id="gate-a4635a7776a7005c"></a> `PermutationMNK` 必须满足元组类型条件。 [cutlass@71275920 第 222 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L222)

<a id="gate-d841c3631d9713d9"></a> `rank_v<AtomLayoutMNK>` 必须等于 `3`。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L220)

<a id="gate-27c93b2aaf6c76a6"></a> `rank_v<AtomLayoutMNK>` 必须等于 `3`。 [cutlass@71275920 第 220 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L220)

<a id="gate-9e9b3944dc84e609"></a> `rank_v<PermutationMNK>` 必须等于 `3`。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L221)

<a id="gate-27a5eaf0e5a33c24"></a> `rank_v<PermutationMNK>` 必须等于 `3`。 [cutlass@71275920 第 221 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L221)

## mma_atom · `TiledMMA::permutation_mnk`

<a id="gate-b780b2bb6c398189"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cutlass@e8ecfad7 第 383 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L383)

<a id="gate-e656e4dc3623ba5d"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cutlass@71275920 第 383 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L383)

## mma_atom · `TiledMMA::thrfrg_A`

<a id="gate-d991d306f93307ca"></a> `atensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L293)

<a id="gate-13fe1a03aee78894"></a> `atensor 的秩` 最小为 `Int<2>{}`。 [cutlass@71275920 第 293 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L293)

## mma_atom · `TiledMMA::thrfrg_B`

<a id="gate-8d63f97d99a56871"></a> `btensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 332 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L332)

<a id="gate-903ac256458cd2bd"></a> `btensor 的秩` 最小为 `Int<2>{}`。 [cutlass@71275920 第 332 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L332)

## mma_atom · `TiledMMA::thrfrg_C`

<a id="gate-857b7a4d3a173b81"></a> `ctensor 的秩` 最小为 `Int<2>{}`。 [cutlass@e8ecfad7 第 254 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L254)

<a id="gate-8455868627c513e5"></a> `ctensor 的秩` 最小为 `Int<2>{}`。 [cutlass@71275920 第 254 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L254)

## mma_atom · `TiledMMA::tile_size_mnk`

<a id="gate-2f3f1e75e41cf2b0"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cutlass@e8ecfad7 第 393 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_atom.hpp#L393)

<a id="gate-05e818d4daaa0c82"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cutlass@71275920 第 393 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_atom.hpp#L393)

## mma_depthwise_simt_tile_iterator · `DepthwiseDirect2dConvSimtTileIterator`

<a id="gate-0ee680fd8d405a21"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@e8ecfad7 第 368 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L368)

<a id="gate-eb8e637496191edd"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@e8ecfad7 第 667 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L667)

<a id="gate-5c1737f6951838be"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@71275920 第 368 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L368)

<a id="gate-d9f5f59681a6db01"></a> `Shape::kRow` 可被 `Policy::WarpShape::kRow` 整除。 [cutlass@71275920 第 667 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L667)

<a id="gate-3ecb3ab0f89bf7a0"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@e8ecfad7 第 382 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L382)

<a id="gate-1096167c796cfab9"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@e8ecfad7 第 692 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L692)

<a id="gate-9a75e99d7ccebda1"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@71275920 第 382 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L382)

<a id="gate-95abf0dfff425926"></a> `ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除。 [cutlass@71275920 第 692 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L692)

<a id="gate-56090b93b1c4949c"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 373 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L373)

<a id="gate-44d55b1d3ccc1c5b"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 673 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L673)

<a id="gate-0ac6ac9c3ecc88df"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@71275920 第 373 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L373)

<a id="gate-7ab6edce06331292"></a> `Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@71275920 第 673 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L673)

<a id="gate-7194830e9d467653"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 372 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L372)

<a id="gate-ee3505a31e9d4097"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@e8ecfad7 第 672 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L672)

<a id="gate-cc63ae2cc7c6c1fe"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@71275920 第 372 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L372)

<a id="gate-c98c7bc63b88bcfe"></a> `Shape::kColumn` 必须大于 `0`。 [cutlass@71275920 第 672 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L672)

<a id="gate-237f10b2caa971d7"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 374 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L374)

<a id="gate-4939042e5d007d3b"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 674 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L674)

<a id="gate-a90eaea1959419bf"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@71275920 第 374 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L374)

<a id="gate-a719de82926200ee"></a> `Shape::kRow / Policy::WarpShape::kRow` 必须大于 `0`。 [cutlass@71275920 第 674 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L674)

<a id="gate-0e3085376e95d1a4"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 371 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L371)

<a id="gate-94006e89d6081b22"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@e8ecfad7 第 671 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L671)

<a id="gate-33438db40bbca718"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@71275920 第 371 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L371)

<a id="gate-9ecd55a48585637c"></a> `Shape::kRow` 必须大于 `0`。 [cutlass@71275920 第 671 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L671)

## mma_depthwise_simt_tile_iterator · `DepthwiseMmaSimtTileIterator`

<a id="gate-85d92e490ba6898a"></a> `Policy::LaneMmaShape::kN` 必须等于 `1`。 [cutlass@e8ecfad7 第 159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L159)

<a id="gate-3438d79c2c199b59"></a> `Policy::LaneMmaShape::kN` 必须等于 `1`。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L159)

## mma_tile_tex · `::print_copy`

<a id="gate-a3f13fa976ac2a03"></a> `D 的秩` 必须等于 `Int<2>{}`。 [LeetCUDA@a7d8838d 第 172 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L172)

<a id="gate-ccfe6060884f94d0"></a> `S 的秩` 必须等于 `Int<2>{}`。 [LeetCUDA@a7d8838d 第 171 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute/mma_tile_tex.cc#L171)

## mma_traits · `::mma_unpack`

<a id="gate-5946894bce2de974"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L120)

<a id="gate-ab51542b78c6f719"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 120 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L120)

<a id="gate-48bddeed1cc397d2"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L121)

<a id="gate-4ac8989140d078f7"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 121 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L121)

<a id="gate-f5ce4cb10cf52248"></a> `TC` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L122)

<a id="gate-0d398112facffb06"></a> `TC` 必须满足寄存器存储条件。 [cutlass@71275920 第 122 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L122)

<a id="gate-5d35ffbdb3e07153"></a> `TD` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L119)

<a id="gate-cac07b921de961f8"></a> `TD` 必须满足寄存器存储条件。 [cutlass@71275920 第 119 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L119)

<a id="gate-96cc0e6203038216"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L141)

<a id="gate-dcac161ab1a5aa6a"></a> `size(rA)` 必须等于 `Int<RegNumA>{}`。 [cutlass@71275920 第 141 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L141)

<a id="gate-b33368eef1da9dc1"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L142)

<a id="gate-c0a04233dfb581af"></a> `size(rB)` 必须等于 `Int<RegNumB>{}`。 [cutlass@71275920 第 142 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L142)

<a id="gate-9b33d227d5859186"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L144)

<a id="gate-0d70d9c04962d7bf"></a> `size(rC)` 必须等于 `Int<RegNumC>{}`。 [cutlass@71275920 第 144 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L144)

<a id="gate-a036cdd089891e26"></a> `size(rD)` 必须等于 `Int<RegNumD>{}`。 [cutlass@e8ecfad7 第 143 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L143)

<a id="gate-b2af4be54002c01b"></a> `size(rD)` 必须等于 `Int<RegNumD>{}`。 [cutlass@71275920 第 143 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L143)

## mma_traits · `MMA_Traits`

<a id="gate-a6077440290c2c7a"></a> `MMAOperation 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 66 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits.hpp#L66)

<a id="gate-1458e9bd881b68f4"></a> `MMAOperation 的字节数` 必须等于 `0`。 [cutlass@71275920 第 66 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits.hpp#L66)

## tcgen05_mma · `::tcgen05_mma`

<a id="gate-3c46490a6571d53b"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 474 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L474)

<a id="gate-d2d1a1d70e9fb662"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 578 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L578)

<a id="gate-400aee9590fa5f4f"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）。 [cccl@87686768 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L38)

<a id="gate-b3510162b43ca43a"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）。 [cccl@87686768 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L122)

<a id="gate-d3adf74dea386c83"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）。 [cccl@87686768 第 473 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L473)

<a id="gate-6ceb3b69c79425d5"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 214 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L214)

<a id="gate-a12b5638120bc5ce"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 334 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L334)

<a id="gate-c46cbd77f1fe3e07"></a> 当 `编译分支 __cccl_ptx_isa >= 860` 生效时，以下任选一项：（`__kind` 必须等于 `kind_f16`）；（`__kind` 必须等于 `kind_tf32`）；（`__kind` 必须等于 `kind_f8f6f4`）；（`__kind` 必须等于 `kind_i8`）。 [cccl@87686768 第 577 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L577)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16`

<a id="gate-7670af7fad34f97f"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 1726 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1726)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_collector_a_discard`

<a id="gate-69ede32700069a48"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5802 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5802)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_collector_a_fill`

<a id="gate-8b1e5e91ea41c3a1"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2742 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2742)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_collector_a_lastuse`

<a id="gate-b6097189ead7c80d"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4782 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4782)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_collector_a_use`

<a id="gate-55790d58e6437347"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3762 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3762)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_tmem_a`

<a id="gate-19a43e3eee861b18"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2234)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_tmem_a_collector_a_discard`

<a id="gate-71d0b936df2d8c78"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 6312 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L6312)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_tmem_a_collector_a_fill`

<a id="gate-1a06f9ffd7eefe37"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3252)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_tmem_a_collector_a_lastuse`

<a id="gate-2108e4fef0c4cfa8"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5292 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5292)

## tcgen05_mma · `::tcgen05_mma_block_scale_block16_tmem_a_collector_a_use`

<a id="gate-d200278abd312950"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4272)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32`

<a id="gate-4e6e24df5bb43357"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 1807 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1807)

<a id="gate-6f2d5ec9c78bc5ba"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 1806 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L1806)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_collector_a_discard`

<a id="gate-4baa1c962d7efc74"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 5883 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5883)

<a id="gate-e6d8110bdaf1a8c9"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 5882 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L5882)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_collector_a_fill`

<a id="gate-445787787f499b7c"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2823 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2823)

<a id="gate-808fdc749b950470"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 2822 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2822)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_collector_a_lastuse`

<a id="gate-2338248e005fb2fe"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 4863 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4863)

<a id="gate-070bb580f60e0bf9"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 4862 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L4862)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_collector_a_use`

<a id="gate-83c74d544201b603"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 3843 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3843)

<a id="gate-57f281de5ce780d2"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 3842 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L3842)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_tmem_a`

<a id="gate-3f19d1cedde83333"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 2315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2315)

<a id="gate-95586bb425adf1d5"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 2314 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L2314)

## tcgen05_mma · `::tcgen05_mma_block_scale_block32_tmem_a_collector_a_discard`

<a id="gate-55d75edfcfd62101"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__cta_group` 必须等于 `cta_group_1`）；（`__cta_group` 必须等于 `cta_group_2`）。 [cccl@87686768 第 6393 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L6393)

<a id="gate-4dbaff9d6be97d69"></a> 当 `编译分支 __cccl_ptx_isa >= 880` 生效时，以下任选一项：（`__kind` 必须等于 `kind_mxf8f6f4`）；（`__kind` 必须等于 `kind_mxf4`）；（`__kind` 必须等于 `kind_mxf4nvf4`）。 [cccl@87686768 第 6392 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/generated/tcgen05_mma.h#L6392)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
