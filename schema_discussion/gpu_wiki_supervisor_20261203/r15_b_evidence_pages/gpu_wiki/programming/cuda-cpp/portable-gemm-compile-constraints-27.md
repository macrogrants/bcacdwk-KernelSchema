# PORTABLE gemm · 编译时的形状与类型条件（27）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## tuple_algorithms · `::append`

<a id="gate-7dd237832ab463f5"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cutlass@df18f5e4 第 807 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L807)

## tuple_algorithms · `::group`

<a id="gate-7b097d52049c1441"></a> 当 `条件分支 (not is_tuple<T>::value)，前项的 else 分支，条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cute-gemm@37f3a01e 第 836 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L836)

<a id="gate-25a061a0cf63d6cd"></a> 当 `条件分支 (not is_tuple<T>::value)，前项的 else 分支，条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cutlass@f3fde583 第 768 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L768)

<a id="gate-a360d712e3770830"></a> 当 `条件分支 (not is_tuple<T>::value)，前项的 else 分支，条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cutlass@df18f5e4 第 788 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L788)

## tuple_algorithms · `::prepend`

<a id="gate-543379c48cac2a0a"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支，条件分支 (N == 1)，前项的 else 分支` 生效时，`N` 必须大于 `1`。 [cute-gemm@37f3a01e 第 898 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L898)

<a id="gate-a19ab4e0b53f51a2"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支，条件分支 (N == 1)，前项的 else 分支` 生效时，`N` 必须大于 `1`。 [cutlass@f3fde583 第 831 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L831)

<a id="gate-fed44f23d42a29fd"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支，条件分支 (N == 1)，前项的 else 分支` 生效时，`N` 必须大于 `1`。 [cutlass@df18f5e4 第 851 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L851)

<a id="gate-d757afac6dbe2a35"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cute-gemm@37f3a01e 第 891 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L891)

<a id="gate-d9cdd869c4db9efe"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cutlass@f3fde583 第 824 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L824)

<a id="gate-4a9930bfb8633951"></a> 当 `条件分支 (is_tuple<T>::value)，条件分支 (N == tuple_size<T>::value)，前项的 else 分支` 生效时，`N` 必须大于 `tuple_size<T>::value`。 [cutlass@df18f5e4 第 844 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L844)

## tuple_algorithms · `::replace`

<a id="gate-1c77d936a41c1a07"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支` 生效时，`N` 必须等于 `0`。 [cutlass@f3fde583 第 662 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L662)

<a id="gate-95ce434add030f76"></a> 当 `条件分支 (is_tuple<T>::value)，前项的 else 分支` 生效时，`N` 必须等于 `0`。 [cutlass@df18f5e4 第 682 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L682)

## tuple_algorithms · `::select`

<a id="gate-80f6950e713d6112"></a> 当 `条件分支 (is_tuple<Indices>::value)，前项的 else 分支` 生效时，`Indices` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 567 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L567)

## tuple_algorithms · `::take`

<a id="gate-674783d6eb414c48"></a> 当 `条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cutlass@f3fde583 第 482 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L482)

<a id="gate-c444fc3ef2153d96"></a> 当 `条件分支 (E == -1)，前项的 else 分支，条件分支 (B <= E)，前项的 else 分支` 生效时，`B` 最大为 `E`。 [cutlass@df18f5e4 第 502 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L502)

## tuple_algorithms · `::transform`

<a id="gate-e2e6e58f4a7bcad5"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cute-gemm@37f3a01e 第 262 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L262)

<a id="gate-daff49eb31162844"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cute-gemm@37f3a01e 第 277 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L277)

<a id="gate-2d5c9cc21ffa9272"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cutlass@f3fde583 第 224 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L224)

<a id="gate-ffc3b8bad6cb6cd4"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cutlass@f3fde583 第 239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L239)

<a id="gate-7a4178278b591fb4"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cutlass@df18f5e4 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L223)

<a id="gate-68071d871c0d9a4d"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T1>::value`。 [cutlass@df18f5e4 第 238 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L238)

<a id="gate-89bcfb25e7724695"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T2>::value`。 [cute-gemm@37f3a01e 第 278 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L278)

<a id="gate-c60d326a15f162fa"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T2>::value`。 [cutlass@f3fde583 第 240 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L240)

<a id="gate-4a2d173e6f051883"></a> 当 `条件分支 (is_tuple<T0>::value)` 生效时，`tuple_size<T0>::value` 必须等于 `tuple_size<T2>::value`。 [cutlass@df18f5e4 第 239 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L239)

## tuple_algorithms · `::unflatten`

<a id="gate-7efd2bae5ce1b5f4"></a> `flat_remainder 的秩` 必须等于 `Int<0>{}`。 [cute-gemm@37f3a01e 第 689 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L689)

<a id="gate-dc5281aba74eb153"></a> `flat_remainder 的秩` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 614 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L614)

<a id="gate-1b909b7e252afd4f"></a> `flat_remainder 的秩` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 634 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L634)

## tuple_algorithms · `::zip`

<a id="gate-56783f9763b23af4"></a> `conjunction<bool_constant<tuple_size<tuple_element_t<0,T>>::value` 必须等于 `tuple_size<tuple_element_t<Is,T>>::value>...>::value`。 [cute-gemm@37f3a01e 第 1029 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L1029)

<a id="gate-4ddd6ce91c5b1d4a"></a> `conjunction<bool_constant<tuple_size<tuple_element_t<0,T>>::value` 必须等于 `tuple_size<tuple_element_t<Is,T>>::value>...>::value`。 [cutlass@f3fde583 第 963 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L963)

<a id="gate-2bcce7aeda97f138"></a> `conjunction<bool_constant<tuple_size<tuple_element_t<0,T>>::value` 必须等于 `tuple_size<tuple_element_t<Is,T>>::value>...>::value`。 [cutlass@df18f5e4 第 983 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L983)

## tuple_algorithms · `::zip2_by`

<a id="gate-dfbf817222bf379e"></a> 当 `条件分支 (is_tuple<TG>::value)` 生效时，`TR` 最小为 `GR`。 [cute-gemm@37f3a01e 第 1094 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L1094)

<a id="gate-dbd7e055b9ac8bc8"></a> 当 `条件分支 (is_tuple<TG>::value)` 生效时，`TR` 最小为 `GR`。 [cutlass@f3fde583 第 1028 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L1028)

<a id="gate-088f792124ac3fec"></a> 当 `条件分支 (is_tuple<TG>::value)` 生效时，`TR` 最小为 `GR`。 [cutlass@df18f5e4 第 1048 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L1048)

<a id="gate-7fe14383a9c82ea0"></a> 当 `条件分支 (is_tuple<TG>::value)，前项的 else 分支` 生效时，`tuple_size<T>::value` 必须等于 `2`。 [cute-gemm@37f3a01e 第 1099 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tuple_algorithms.hpp#L1099)

<a id="gate-6c50ce0b6366bfc5"></a> 当 `条件分支 (is_tuple<TG>::value)，前项的 else 分支` 生效时，`tuple_size<T>::value` 必须等于 `2`。 [cutlass@f3fde583 第 1033 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tuple_algorithms.hpp#L1033)

<a id="gate-10244ef2fe8649ae"></a> 当 `条件分支 (is_tuple<TG>::value)，前项的 else 分支` 生效时，`tuple_size<T>::value` 必须等于 `2`。 [cutlass@df18f5e4 第 1053 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/algorithm/tuple_algorithms.hpp#L1053)

## underscore · `::dice`

<a id="gate-327ab48b7d864f5c"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cute-gemm@37f3a01e 第 169 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/underscore.hpp#L169)

<a id="gate-645535c5fa194090"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@f3fde583 第 169 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/underscore.hpp#L169)

## underscore · `::lift_dice`

<a id="gate-627bd4eb2ef20408"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cute-gemm@37f3a01e 第 149 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/underscore.hpp#L149)

<a id="gate-7ab8f4b02c516e6b"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@f3fde583 第 149 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/underscore.hpp#L149)

## underscore · `::lift_slice`

<a id="gate-066fa3a3b65d8e70"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cute-gemm@37f3a01e 第 106 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/underscore.hpp#L106)

<a id="gate-470c20feb4d88d3f"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@f3fde583 第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/underscore.hpp#L106)

## underscore · `::slice`

<a id="gate-0fcd058d94dfe3c9"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cute-gemm@37f3a01e 第 126 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/underscore.hpp#L126)

<a id="gate-4456426359cca080"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/underscore.hpp#L126)

## warp_iterator_from_smem · `WarpIteratorFromSmem`

<a id="gate-91fc95e0ce421297"></a> `InstructionCount::kColumn * kAccessesInner` 必须等于 `4`。 [cutlass@f3fde583 第 188 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L188)

<a id="gate-fb4dcd609a80ab82"></a> 以下任选一项：（`InstructionShape::kColumn` 必须等于 `8`）；（`InstructionShape::kColumn` 必须等于 `16`）。 [cutlass@f3fde583 第 86 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L86)

<a id="gate-a0edabe81c4331d4"></a> `InstructionShape::kRow` 必须等于 `16`。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L85)

<a id="gate-3947955dd1a3396b"></a> `kOperand` 必须等于 `Operand::kA`。 [cutlass@f3fde583 第 67 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L67)

<a id="gate-bda71c44f09bd3a4"></a> 以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [cutlass@f3fde583 第 72 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L72)

<a id="gate-43f60aeba51695f8"></a> `kTilesPerInstruction` 必须等于 `2`。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L145)

<a id="gate-36693659e2ed6f03"></a> `sizeof_bits<Element>::value` 必须等于 `16`。 [cutlass@f3fde583 第 78 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L78)

## warp_iterator_from_smem · `WarpIteratorFromSmem::if`

<a id="gate-5137a7182f2f896f"></a> `InstructionCount::kRow * kTilesPerInstruction` 必须等于 `4`。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L172)

## workspace · `::fill_workspace`

<a id="gate-e3f2c525fac73551"></a> 当 `编译分支 !defined(__CUDACC_RTC__)` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `2`）；（`T 的字节数` 必须等于 `1`）。 [cute-gemm@37f3a01e 第 88 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/workspace.h#L88)

<a id="gate-29462f99ceeb635a"></a> 当 `编译分支 !defined(__CUDACC_RTC__)` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `2`）；（`T 的字节数` 必须等于 `1`）。 [cutlass@f3fde583 第 99 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/workspace.h#L99)

<a id="gate-66d5db1e9e502aa1"></a> 当 `编译分支 !defined(__CUDACC_RTC__)` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `2`）；（`T 的字节数` 必须等于 `1`）。 [cutlass@df18f5e4 第 95 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/workspace.h#L95)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
