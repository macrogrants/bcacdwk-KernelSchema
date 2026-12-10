# PORTABLE gemm · 编译时的形状与类型条件（15）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_accum_lambda_iterator · `AccumLambdaIteratorSm70::reduceSameRow`

<a id="gate-3f8e7c598a6a2ac1"></a> `Element`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L168)

## mma_atom · `::partition_shape_A`

<a id="gate-2e61a5aadd832fff"></a> `R` 最小为 `2`。 [cute-gemm@37f3a01e 第 645 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L645)

## mma_atom · `::partition_shape_B`

<a id="gate-d7851040a967543b"></a> `R` 最小为 `2`。 [cute-gemm@37f3a01e 第 660 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L660)

## mma_atom · `::partition_shape_C`

<a id="gate-fc8a800abc227c48"></a> `R` 最小为 `2`。 [cute-gemm@37f3a01e 第 617 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L617)

## mma_atom · `::print_latex_mma`

<a id="gate-07e611aa9e523e8b"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 834 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L834)

<a id="gate-8ba54b37219bb903"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 786 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L786)

<a id="gate-559778e82dae28c4"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 835 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L835)

<a id="gate-dbdf12840a2296c0"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 787 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L787)

<a id="gate-e7d21efc73fca61c"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 833 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L833)

<a id="gate-67ee6158cb3f7bfc"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 785 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L785)

## mma_atom · `::print_layout_mma`

<a id="gate-2fb2600215b83ad3"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 778 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L778)

<a id="gate-9ee7544af44d4ae0"></a> `A 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 887 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L887)

<a id="gate-be10327eac69ab2d"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 779 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L779)

<a id="gate-ef582cf79b48db07"></a> `B 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 888 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L888)

<a id="gate-fdcbb3deeb4cbfb3"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cute-gemm@37f3a01e 第 777 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L777)

<a id="gate-a985a1c888d8bc35"></a> `C 的秩` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 886 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L886)

## mma_atom · `MMA_Atom<MMA_Traits<Args...>>::call`

<a id="gate-6f96f4b5a57bbaf4"></a> `ALayout::rank` 必须等于 `1`。 [cute-gemm@37f3a01e 第 102 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L102)

<a id="gate-ce197710c0aa77e5"></a> `BLayout::rank` 必须等于 `1`。 [cute-gemm@37f3a01e 第 103 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L103)

<a id="gate-01b90d48b6fec31d"></a> `CLayout::rank` 必须等于 `1`。 [cute-gemm@37f3a01e 第 104 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L104)

<a id="gate-85b2b14ee221645d"></a> `DLayout::rank` 必须等于 `1`。 [cute-gemm@37f3a01e 第 101 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L101)

## mma_atom · `MMA_Atom<MMA_Traits<Args...>>::make_fragment_A`

<a id="gate-d47668aad036789e"></a> 当 `条件分支 (has_dereference<FrgTypeA>::value)` 生效时，`ValTypeA`、`typename remove_cvref_t<ATensor>::value_type` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 158 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L158)

<a id="gate-5878fd6ca372bbdd"></a> `atensor 的秩` 最小为 `Int<3>{}`。 [cute-gemm@37f3a01e 第 153 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L153)

<a id="gate-9248878e910afa7e"></a> `atensor 的 mode 0 长度` 必须等于 `size<1>(LayoutA_TV{})`。 [cute-gemm@37f3a01e 第 154 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L154)

## mma_atom · `MMA_Atom<MMA_Traits<Args...>>::make_fragment_B`

<a id="gate-a2d16b4ab597e8a3"></a> 当 `条件分支 (has_dereference<FrgTypeB>::value)` 生效时，`ValTypeB`、`typename remove_cvref_t<BTensor>::value_type` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 180 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L180)

<a id="gate-8b4bc0c345dddaaa"></a> `btensor 的秩` 最小为 `Int<3>{}`。 [cute-gemm@37f3a01e 第 175 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L175)

<a id="gate-9fe12da77e554f5a"></a> `btensor 的 mode 0 长度` 必须等于 `size<1>(LayoutB_TV{})`。 [cute-gemm@37f3a01e 第 176 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L176)

## mma_atom · `MMA_Atom<MMA_Traits<Args...>>::make_fragment_C`

<a id="gate-e4256d5bd00e8244"></a> `ctensor 的秩` 最小为 `Int<3>{}`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L137)

<a id="gate-86b4c757f3740c10"></a> `ctensor 的 mode 0 长度` 必须等于 `size<1>(LayoutC_TV{})`。 [cute-gemm@37f3a01e 第 138 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L138)

## mma_atom · `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::call`

<a id="gate-257cbaf6dd776a75"></a> `ALayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L100)

<a id="gate-2ab33dcb9b2eba88"></a> `ALayout::rank` 必须等于 `1`。 [cutlass@df18f5e4 第 100 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L100)

<a id="gate-2b70631487f6a9dd"></a> `BLayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L101)

<a id="gate-a750afecddd30341"></a> `BLayout::rank` 必须等于 `1`。 [cutlass@df18f5e4 第 101 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L101)

<a id="gate-23bd41b8f9407260"></a> `CLayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L102)

<a id="gate-8ff45474fe2e34ee"></a> `CLayout::rank` 必须等于 `1`。 [cutlass@df18f5e4 第 102 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L102)

<a id="gate-89a600f7d96aea41"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L99)

<a id="gate-2870034fb7fed623"></a> `DLayout::rank` 必须等于 `1`。 [cutlass@df18f5e4 第 99 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L99)

## mma_atom · `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_A`

<a id="gate-b2fffb6783eb00be"></a> 当 `条件分支 (has_dereference<FrgTypeA>::value)` 生效时，以下任选一项：（`ValTypeA`、`typename remove_cvref_t<ATensor>::value_type` 必须满足“类型相同”）；（同时满足：（`sizeof_bits_v<typename remove_cvref_t<ATensor>::value_type>` 必须等于 `8`）；（以下任选一项：（`sizeof_bits_v<ValTypeA>` 必须等于 `8`）；（`sizeof_bits_v<ValTypeA>` 必须等于 `6`）；（`sizeof_bits_v<ValTypeA>` 必须等于 `4`）））。 [cutlass@df18f5e4 第 156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L156)

<a id="gate-fbc36342cee49d8b"></a> `atensor 的秩` 最小为 `Int<3>{}`。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L151)

<a id="gate-1ed9a3217e19bcfc"></a> `atensor 的秩` 最小为 `Int<3>{}`。 [cutlass@df18f5e4 第 151 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L151)

<a id="gate-7611407985a2d25b"></a> `atensor 的 mode 0 长度` 必须等于 `size<1>(LayoutA_TV{})`。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L152)

<a id="gate-c368d309ea43f841"></a> `atensor 的 mode 0 长度` 必须等于 `size<1>(LayoutA_TV{})`。 [cutlass@df18f5e4 第 152 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L152)

## mma_atom · `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_B`

<a id="gate-a963d165b65ee81c"></a> 当 `条件分支 (has_dereference<FrgTypeB>::value)` 生效时，以下任选一项：（`ValTypeB`、`typename remove_cvref_t<BTensor>::value_type` 必须满足“类型相同”）；（同时满足：（`sizeof_bits_v<typename remove_cvref_t<BTensor>::value_type>` 必须等于 `8`）；（以下任选一项：（`sizeof_bits_v<ValTypeB>` 必须等于 `8`）；（`sizeof_bits_v<ValTypeB>` 必须等于 `6`）；（`sizeof_bits_v<ValTypeB>` 必须等于 `4`）））。 [cutlass@f3fde583 第 182 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L182)

<a id="gate-620b834cb9dbcbb8"></a> 当 `条件分支 (has_dereference<FrgTypeB>::value)` 生效时，以下任选一项：（`ValTypeB`、`typename remove_cvref_t<BTensor>::value_type` 必须满足“类型相同”）；（同时满足：（`sizeof_bits_v<typename remove_cvref_t<BTensor>::value_type>` 必须等于 `8`）；（以下任选一项：（`sizeof_bits_v<ValTypeB>` 必须等于 `8`）；（`sizeof_bits_v<ValTypeB>` 必须等于 `6`）；（`sizeof_bits_v<ValTypeB>` 必须等于 `4`）））。 [cutlass@df18f5e4 第 181 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L181)

<a id="gate-016ebf795d76376c"></a> `btensor 的秩` 最小为 `Int<3>{}`。 [cutlass@f3fde583 第 177 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L177)

<a id="gate-4dd73ad111e822f8"></a> `btensor 的秩` 最小为 `Int<3>{}`。 [cutlass@df18f5e4 第 176 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L176)

<a id="gate-6f6284ef29627072"></a> `btensor 的 mode 0 长度` 必须等于 `size<1>(LayoutB_TV{})`。 [cutlass@f3fde583 第 178 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L178)

<a id="gate-fa0420d006b0a996"></a> `btensor 的 mode 0 长度` 必须等于 `size<1>(LayoutB_TV{})`。 [cutlass@df18f5e4 第 177 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L177)

## mma_atom · `MMA_Atom<MMA_Traits<MMAOperation, Args...>>::make_fragment_C`

<a id="gate-6181c25e2f7a27b4"></a> `ctensor 的秩` 最小为 `Int<3>{}`。 [cutlass@f3fde583 第 135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L135)

<a id="gate-7f168d918c6a9d2f"></a> `ctensor 的秩` 最小为 `Int<3>{}`。 [cutlass@df18f5e4 第 135 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L135)

<a id="gate-91bef65f54fa65d7"></a> `ctensor 的 mode 0 长度` 必须等于 `size<1>(LayoutC_TV{})`。 [cutlass@f3fde583 第 136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L136)

<a id="gate-fe98c4fd93b59cb5"></a> `ctensor 的 mode 0 长度` 必须等于 `size<1>(LayoutC_TV{})`。 [cutlass@df18f5e4 第 136 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L136)

## mma_atom · `TiledMMA`

<a id="gate-431bbcd1658a0cf1"></a> `PermutationMNK` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 217 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L217)

<a id="gate-289602d3ec93065e"></a> `PermutationMNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 223 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L223)

<a id="gate-222f5a82bb75519e"></a> `PermutationMNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 222 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L222)

<a id="gate-2d36bccf04242f82"></a> `PermutationMNK` 必须满足元组类型条件。 [cutlass@f3fde583 第 222 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L222)

<a id="gate-54f9be36f412ee9a"></a> `PermutationMNK` 必须满足元组类型条件。 [cutlass@df18f5e4 第 221 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L221)

<a id="gate-0e877bce751f1126"></a> `rank_v<AtomLayoutMNK>` 必须等于 `3`。 [cute-gemm@37f3a01e 第 214 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L214)

<a id="gate-62b38e8a8d565489"></a> `rank_v<AtomLayoutMNK>` 必须等于 `3`。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L220)

<a id="gate-3f807aac28dffd45"></a> `rank_v<AtomLayoutMNK>` 必须等于 `3`。 [cutlass@df18f5e4 第 219 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L219)

<a id="gate-2d35d78fb1fc7c06"></a> `rank_v<PermutationMNK>` 必须等于 `3`。 [cute-gemm@37f3a01e 第 215 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L215)

<a id="gate-8f0ca3c88ed23d0d"></a> `rank_v<PermutationMNK>` 必须等于 `3`。 [cutlass@f3fde583 第 221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L221)

<a id="gate-3ee606010124db93"></a> `rank_v<PermutationMNK>` 必须等于 `3`。 [cutlass@df18f5e4 第 220 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L220)

## mma_atom · `TiledMMA::permutation_mnk`

<a id="gate-5b5dd85ac7865ec7"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cutlass@f3fde583 第 383 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L383)

<a id="gate-9340f65b628809f0"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cutlass@df18f5e4 第 382 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L382)

## mma_atom · `TiledMMA::thrfrg_A`

<a id="gate-5641b68740bd9943"></a> `atensor 的秩` 最小为 `Int<2>{}`。 [cute-gemm@37f3a01e 第 290 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L290)

<a id="gate-2e2c395f86633dfb"></a> `atensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 293 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L293)

<a id="gate-51be56a18de2f078"></a> `atensor 的秩` 最小为 `Int<2>{}`。 [cutlass@df18f5e4 第 292 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L292)

## mma_atom · `TiledMMA::thrfrg_B`

<a id="gate-18d5048ce5de522f"></a> `btensor 的秩` 最小为 `Int<2>{}`。 [cute-gemm@37f3a01e 第 332 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L332)

<a id="gate-a673da62faa0b30e"></a> `btensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 332 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L332)

<a id="gate-542d19a33632c982"></a> `btensor 的秩` 最小为 `Int<2>{}`。 [cutlass@df18f5e4 第 331 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L331)

## mma_atom · `TiledMMA::thrfrg_C`

<a id="gate-6bab3b7457940a6a"></a> `ctensor 的秩` 最小为 `Int<2>{}`。 [cute-gemm@37f3a01e 第 248 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L248)

<a id="gate-e0ea90023ad41028"></a> `ctensor 的秩` 最小为 `Int<2>{}`。 [cutlass@f3fde583 第 254 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L254)

<a id="gate-8100058579826824"></a> `ctensor 的秩` 最小为 `Int<2>{}`。 [cutlass@df18f5e4 第 253 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L253)

## mma_atom · `TiledMMA::tile_size_mnk`

<a id="gate-20738e8388beb22f"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cute-gemm@37f3a01e 第 386 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L386)

<a id="gate-27cefb68d6d7a126"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cutlass@f3fde583 第 393 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L393)

<a id="gate-51890519f43fa43d"></a> 同时满足：（`0` 最大为 `I`）；（`I` 必须小于 `3`）。 [cutlass@df18f5e4 第 392 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L392)

## mma_base · `MmaBase`

<a id="gate-fa85447b0b9b02e0"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cute-gemm@37f3a01e 第 132 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_base.h#L132)

<a id="gate-506692213dd2db82"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@e8ecfad7 第 132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_base.h#L132)

<a id="gate-9e1953c334a98126"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@f3fde583 第 132 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_base.h#L132)

<a id="gate-7627da89f6a2598c"></a> `kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 128 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_base.h#L128)

<a id="gate-e1cb41326b4aa91e"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_base.h#L128)

<a id="gate-688beac8a1438a0b"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 128 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_base.h#L128)

## mma_complex_tensor_op · `::operator()`

<a id="gate-6b73962ad09e93d6"></a> `InstMmaOperandA::kElements` 必须等于 `4`。 [cute-gemm@37f3a01e 第 738 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L738)

<a id="gate-af739a4d043110d5"></a> `InstMmaOperandA::kElements` 必须等于 `4`。 [cutlass@e8ecfad7 第 738 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L738)

<a id="gate-98b034be9194036c"></a> `InstMmaOperandA::kElements` 必须等于 `4`。 [cutlass@f3fde583 第 738 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L738)

<a id="gate-4b2cc7f866638498"></a> `InstMmaOperandA::kElements` 必须等于 `4`。 [cutlass@df18f5e4 第 738 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L738)

<a id="gate-197861bfdec336aa"></a> `InstMmaOperandB::kElements` 必须等于 `2`。 [cute-gemm@37f3a01e 第 742 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L742)

<a id="gate-dcf3967cece3ab7c"></a> `InstMmaOperandB::kElements` 必须等于 `2`。 [cutlass@e8ecfad7 第 742 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L742)

<a id="gate-8306a3198a1f8d4d"></a> `InstMmaOperandB::kElements` 必须等于 `2`。 [cutlass@f3fde583 第 742 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L742)

<a id="gate-989b50f044740a83"></a> `InstMmaOperandB::kElements` 必须等于 `2`。 [cutlass@df18f5e4 第 742 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L742)

<a id="gate-2b2adcbef52bef46"></a> `MmaOperandA::kElements` 必须等于 `1`。 [cute-gemm@37f3a01e 第 447 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L447)

<a id="gate-965d980574730e52"></a> `MmaOperandA::kElements` 必须等于 `1`。 [cutlass@e8ecfad7 第 447 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L447)

<a id="gate-b1269d9f9ed903ce"></a> `MmaOperandA::kElements` 必须等于 `1`。 [cutlass@f3fde583 第 447 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L447)

<a id="gate-88a291c6b9ec15b4"></a> `MmaOperandA::kElements` 必须等于 `1`。 [cutlass@df18f5e4 第 447 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L447)

<a id="gate-d5fefc9485021191"></a> `MmaOperandB::kElements` 必须等于 `1`。 [cute-gemm@37f3a01e 第 451 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L451)

<a id="gate-5d3cc02a1d95a61d"></a> `MmaOperandB::kElements` 必须等于 `1`。 [cutlass@e8ecfad7 第 451 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L451)

<a id="gate-80a8d757aad46f5b"></a> `MmaOperandB::kElements` 必须等于 `1`。 [cutlass@f3fde583 第 451 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L451)

<a id="gate-fda0394ff4184363"></a> `MmaOperandB::kElements` 必须等于 `1`。 [cutlass@df18f5e4 第 451 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L451)

<a id="gate-2f0c6ae6f8c024b3"></a> `cutlass::gemm::GemmShape<16`、`8, 8>, typename ArchMmaOperator::Shape` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 735 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L735)

<a id="gate-979725d3ab82648c"></a> `cutlass::gemm::GemmShape<16`、`8, 8>, typename ArchMmaOperator::Shape` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 735 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L735)

<a id="gate-b6bae866034e3d9b"></a> `cutlass::gemm::GemmShape<16`、`8, 8>, typename ArchMmaOperator::Shape` 必须满足“类型相同”。 [cutlass@f3fde583 第 735 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L735)

<a id="gate-04210392ae5842cb"></a> `cutlass::gemm::GemmShape<16`、`8, 8>, typename ArchMmaOperator::Shape` 必须满足“类型相同”。 [cutlass@df18f5e4 第 735 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L735)

## mma_complex_tensor_op · `MmaComplexTensorOp`

<a id="gate-5581ecf4889a6bc9"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cute-gemm@37f3a01e 第 385 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L385)

<a id="gate-f9bcfb01f51f67f3"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cute-gemm@37f3a01e 第 677 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L677)

<a id="gate-8afb299203a080fa"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cute-gemm@37f3a01e 第 985 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L985)

<a id="gate-4974b282b993ef47"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@e8ecfad7 第 385 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L385)

<a id="gate-0e44b80a5d526361"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@e8ecfad7 第 677 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L677)

<a id="gate-f61d8c95b6dd8cb7"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@e8ecfad7 第 985 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L985)

<a id="gate-5cedcc8db8f12b4a"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@f3fde583 第 385 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L385)

<a id="gate-84aea5265ec2a179"></a> 同时满足：（`Shape::kM` 可被 `ArchMmaOperator::Shape::kM` 整除）；（`Shape::kN` 可被 `ArchMmaOperator::Shape::kN` 整除）。 [cutlass@f3fde583 第 677 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L677)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
