# PORTABLE gemm · 编译时的形状与类型条件（25）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## stride · `::crd2crd`

<a id="gate-f0258341664bb9e0"></a> 当 `条件分支 (is_tuple<Coord>::value && is_tuple<SShape>::value && is_tuple<DShape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<DShape>::value`。 [cutlass@f3fde583 第 262 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L262)

<a id="gate-a516c46e266c3689"></a> 当 `条件分支 (is_tuple<Coord>::value && is_tuple<SShape>::value && is_tuple<DShape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<SShape>::value`。 [cute-gemm@37f3a01e 第 253 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L253)

<a id="gate-b122a64db880113f"></a> 当 `条件分支 (is_tuple<Coord>::value && is_tuple<SShape>::value && is_tuple<DShape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<SShape>::value`。 [cutlass@f3fde583 第 261 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L261)

## stride · `::crd2idx`

<a id="gate-4fe9461d450c406d"></a> 当 `条件分支 (is_integral<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 150 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L150)

<a id="gate-fedc419b6738cc05"></a> 当 `条件分支 (is_integral<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 158 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L158)

<a id="gate-203ca8b791192b36"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Coord 的字节数` 必须等于 `0`。 [cute-gemm@37f3a01e 第 104 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L104)

<a id="gate-92273198781b3efa"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Coord 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 112 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L112)

<a id="gate-0c50c3d49a2965dc"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size< Shape>::value`。 [cute-gemm@37f3a01e 第 100 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L100)

<a id="gate-be26fd713ebe16ec"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size< Shape>::value`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L108)

<a id="gate-12e27de63f21bbc2"></a> 当 `条件分支 (is_integral<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value)，前项的 else 分支` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Shape>::value`。 [cute-gemm@37f3a01e 第 152 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L152)

<a id="gate-43fe5ab164fe2c60"></a> 当 `条件分支 (is_integral<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value)，前项的 else 分支` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Shape>::value`。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L160)

<a id="gate-9faef2383acb7894"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Stride>::value`。 [cute-gemm@37f3a01e 第 101 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L101)

<a id="gate-76e03a664dc6c0d6"></a> 当 `条件分支 (is_tuple<Coord>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@f3fde583 第 109 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L109)

<a id="gate-76aa15e462df1091"></a> 当 `条件分支 (is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cute-gemm@37f3a01e 第 108 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L108)

<a id="gate-057b63e2d76d624c"></a> 当 `条件分支 (is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L116)

## stride · `::idx2crd`

<a id="gate-4e10f15d03570376"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Index 的字节数` 必须等于 `0`。 [cute-gemm@37f3a01e 第 187 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L187)

<a id="gate-d81ecd37984b55a3"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Index 的字节数` 必须等于 `0`。 [cute-gemm@37f3a01e 第 228 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L228)

<a id="gate-4545ce4d2e23ec0f"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Index 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L195)

<a id="gate-9e3366b24d325538"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Index 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L236)

<a id="gate-9cc0d67f29ddc67a"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size< Shape>::value`。 [cute-gemm@37f3a01e 第 183 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L183)

<a id="gate-df004c55d0177520"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size< Shape>::value`。 [cutlass@f3fde583 第 191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L191)

<a id="gate-b14251cc99c591d5"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size<Shape>::value`。 [cute-gemm@37f3a01e 第 225 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L225)

<a id="gate-5e2fcad53e9dd306"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size<Shape>::value`。 [cutlass@f3fde583 第 233 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L233)

<a id="gate-db0083e15f055219"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size<Stride>::value`。 [cute-gemm@37f3a01e 第 184 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L184)

<a id="gate-548c4b5828c6b1df"></a> 当 `条件分支 (is_tuple<Index>::value)，条件分支 (is_tuple<Shape>::value)` 生效时，`tuple_size<Index>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L192)

<a id="gate-f30b3018980e196a"></a> 当 `条件分支 (is_tuple<Index>::value)，前项的 else 分支，条件分支 (is_tuple<Shape>::value)，条件分支 (is_tuple<Stride>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cute-gemm@37f3a01e 第 192 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/stride.hpp#L192)

<a id="gate-deadaa8a559de336"></a> 当 `条件分支 (is_tuple<Index>::value)，前项的 else 分支，条件分支 (is_tuple<Shape>::value)，条件分支 (is_tuple<Stride>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@f3fde583 第 200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/stride.hpp#L200)

## subbyte_reference · `ConstSubbyteReference`

<a id="gate-2abba72edb341609"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [cute-gemm@37f3a01e 第 76 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L76)

<a id="gate-8085e18b31ca6ccf"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [cutlass@f3fde583 第 113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L113)

<a id="gate-6abadc639da2abe0"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [cute-gemm@37f3a01e 第 1015 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L1015)

<a id="gate-17f4d518664cf19a"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [cutlass@f3fde583 第 1056 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L1056)

## subbyte_reference · `StorageContainerCalculator`

<a id="gate-8416afd41723b6e2"></a> `kContainerTypeNumBits` 必须不同于 `0`。 [cutlass@f3fde583 第 73 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L73)

<a id="gate-5de000591b2b27fe"></a> `kContainerTypeNumBits % sizeof_bits<Element>::value` 必须等于 `0`。 [cutlass@f3fde583 第 65 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L65)

<a id="gate-5cf4857916160890"></a> `kContainerTypeNumBytes` 必须不同于 `0`。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L75)

<a id="gate-3e00806c46babfca"></a> `kContainerTypeNumLogicalElements` 必须不同于 `0`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L74)

## subbyte_reference · `SubbyteReference`

<a id="gate-205a404a6713207f"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [cute-gemm@37f3a01e 第 322 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L322)

<a id="gate-c3b00e5db918fb63"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [cutlass@f3fde583 第 359 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L359)

<a id="gate-50e342e1395849a7"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [cute-gemm@37f3a01e 第 642 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L642)

<a id="gate-ac13791cca1be4b9"></a> `sizeof_bits<Element>::value` 最大为 `sizeof_bits<StorageVec>::value`。 [cutlass@f3fde583 第 683 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L683)

## swizzle · `::composition`

<a id="gate-3ec908acabc890bf"></a> `S0` 必须等于 `S1`。 [cute-gemm@37f3a01e 第 119 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L119)

<a id="gate-ff8192bf22e127b5"></a> `S0` 必须等于 `S1`。 [cutlass@f3fde583 第 125 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L125)

## swizzle · `::downcast`

<a id="gate-d915f47a7291d598"></a> 输入的置位数必须为一，传入 `N`。 [cute-gemm@37f3a01e 第 391 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L391)

<a id="gate-1883ebcc51f24723"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@f3fde583 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L397)

## swizzle · `::make_mixed_bits`

<a id="gate-fc3fbe27ce101504"></a> `DynamicType` 必须满足整型条件。 [cute-gemm@37f3a01e 第 163 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L163)

<a id="gate-8723be4891e18023"></a> `DynamicType` 必须满足整型条件。 [cutlass@f3fde583 第 169 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L169)

## swizzle · `::make_swizzle`

<a id="gate-83c16327a35bd13b"></a> `(Y &#124; Z)` 必须等于 `Swizzle<BZ,M,S>::swizzle_code`。 [cute-gemm@37f3a01e 第 109 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L109)

<a id="gate-4266c09f7acdf1d4"></a> `(Y &#124; Z)` 必须等于 `Swizzle<BZ,M,S>::swizzle_code`。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L115)

<a id="gate-0dde27a5d64b3b97"></a> `BZ` 必须等于 `BY`。 [cute-gemm@37f3a01e 第 104 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L104)

<a id="gate-0223da0963b53481"></a> `BZ` 必须等于 `BY`。 [cutlass@f3fde583 第 110 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L110)

## swizzle · `::safe_div`

<a id="gate-d56a5c3687101245"></a> 输入的置位数必须为一，传入 `uint32_t(S1)`。 [cute-gemm@37f3a01e 第 363 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L363)

<a id="gate-e35c6959605212e5"></a> 输入的置位数必须为一，传入 `uint32_t(S1)`。 [cutlass@f3fde583 第 369 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L369)

## swizzle · `::to_mixed_bits`

<a id="gate-8f5b6672bbb24fe6"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value && is_integral<Stride>::value && is_integral<Coord>::value)` 生效时，以下任选一项：（`decltype(shape*stride)::value` 必须等于 `0`）；（输入的置位数必须为一，传入 `decltype(shape*stride)::value`）。 [cute-gemm@37f3a01e 第 420 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L420)

<a id="gate-32b7eb83819dee97"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value && is_integral<Stride>::value && is_integral<Coord>::value)` 生效时，以下任选一项：（`decltype(shape*stride)::value` 必须等于 `0`）；（输入的置位数必须为一，传入 `decltype(shape*stride)::value`）。 [cutlass@f3fde583 第 442 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L442)

<a id="gate-a91ce4d791f02097"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value && is_integral<Stride>::value && is_integral<Coord>::value)，前项的 else 分支` 生效时，同时满足：（`Shape` 必须满足整型条件）；（`Stride` 必须满足整型条件）；（`Coord` 必须满足整型条件）。 [cute-gemm@37f3a01e 第 423 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L423)

<a id="gate-85cefa7cd91fb65a"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)，前项的 else 分支，条件分支 (is_integral<Shape>::value && is_integral<Stride>::value && is_integral<Coord>::value)，前项的 else 分支` 生效时，同时满足：（`Shape` 必须满足整型条件）；（`Stride` 必须满足整型条件）；（`Coord` 必须满足整型条件）。 [cutlass@f3fde583 第 445 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L445)

<a id="gate-60d1d8d7b331a5a1"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Coord >::value`。 [cute-gemm@37f3a01e 第 416 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L416)

<a id="gate-a5067a54f22e4f39"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Coord >::value`。 [cutlass@f3fde583 第 438 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L438)

<a id="gate-ef634bc87fba81cf"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cute-gemm@37f3a01e 第 415 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L415)

<a id="gate-16192888a2395766"></a> 当 `条件分支 (is_tuple<Shape>::value && is_tuple<Stride>::value && is_tuple<Coord>::value)` 生效时，`tuple_size<Shape>::value` 必须等于 `tuple_size<Stride>::value`。 [cutlass@f3fde583 第 437 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L437)

## swizzle · `::upcast`

<a id="gate-e96339feb4abb072"></a> 输入的置位数必须为一，传入 `N`。 [cute-gemm@37f3a01e 第 374 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L374)

<a id="gate-5a1b85410cdd2125"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@f3fde583 第 380 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L380)

## swizzle · `MixedBits`

<a id="gate-463ff4d334b0c64d"></a> `(StaticInt & StaticFlags)` 必须等于 `0`。 [cute-gemm@37f3a01e 第 148 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L148)

<a id="gate-beac56dabdf532e8"></a> `(StaticInt & StaticFlags)` 必须等于 `0`。 [cutlass@f3fde583 第 154 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L154)

<a id="gate-bed88dcc8d383cbe"></a> `StaticFlags` 必须不同于 `0`。 [cute-gemm@37f3a01e 第 147 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L147)

<a id="gate-f30d7241cb0dd8da"></a> `StaticFlags` 必须不同于 `0`。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L153)

## swizzle · `Swizzle`

<a id="gate-45cc39260a97f99a"></a> `abs(num_shft)` 最小为 `num_bits`。 [cute-gemm@37f3a01e 第 65 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L65)

<a id="gate-123ca30856ab19fb"></a> `abs(num_shft)` 最小为 `num_bits`。 [cutlass@f3fde583 第 63 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L63)

<a id="gate-387e2fc286937565"></a> `num_base` 最小为 `0`。 [cute-gemm@37f3a01e 第 63 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L63)

<a id="gate-7abc5001edbd3d22"></a> `num_base` 最小为 `0`。 [cutlass@f3fde583 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L61)

<a id="gate-fdfdd24f7f72af83"></a> `num_bits` 最小为 `0`。 [cute-gemm@37f3a01e 第 64 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle.hpp#L64)

<a id="gate-40db609cee92360c"></a> `num_bits` 最小为 `0`。 [cutlass@f3fde583 第 62 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle.hpp#L62)

## swizzle_layout · `::downcast`

<a id="gate-95dfe6697981f34d"></a> 输入的置位数必须为一，传入 `N`。 [cute-gemm@37f3a01e 第 426 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle_layout.hpp#L426)

<a id="gate-0a5c75311988ef7e"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@f3fde583 第 433 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle_layout.hpp#L433)

<a id="gate-52fa52ba74b07df4"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@df18f5e4 第 428 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/swizzle_layout.hpp#L428)

## swizzle_layout · `::logical_product`

<a id="gate-070e7d2022f39e71"></a> `tiler.offset()` 必须等于 `Int<0>{}`。 [cute-gemm@37f3a01e 第 528 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle_layout.hpp#L528)

<a id="gate-9bffeefcd4fe5a7a"></a> `tiler.offset()` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 556 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle_layout.hpp#L556)

<a id="gate-ba02827363095856"></a> `tiler.offset()` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 551 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/swizzle_layout.hpp#L551)

## swizzle_layout · `::recast_layout`

<a id="gate-58a8b26cb303d709"></a> 当 `条件分支 (scale::num == 1 && scale::den == 1)，前项的 else 分支，条件分支 (scale::num == 1)，前项的 else 分支，条件分支 (scale::den == 1)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 448 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle_layout.hpp#L448)

## swizzle_layout · `::test_swizzle_2d`

<a id="gate-ed23bfa21765ea63"></a> 以下任选一项：（`decltype(layout(sliced_tensor))` 必须满足编译期静态形状或布局条件）；（`decltype(layout(sw_tensor_2))` 必须排除编译期静态形状或布局条件）。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/swizzle_layout.cpp#L64)

<a id="gate-41b42f1cdf114df4"></a> 以下任选一项：（`decltype(layout(sliced_tensor))` 必须满足编译期静态形状或布局条件）；（`decltype(layout(sw_tensor_2))` 必须排除编译期静态形状或布局条件）。 [cutlass@f3fde583 第 85 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/swizzle_layout.cpp#L85)

## swizzle_layout · `::upcast`

<a id="gate-4067560f48ec24e7"></a> 输入的置位数必须为一，传入 `N`。 [cute-gemm@37f3a01e 第 409 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/swizzle_layout.hpp#L409)

<a id="gate-cf2ab892d26712d7"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@f3fde583 第 416 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/swizzle_layout.hpp#L416)

<a id="gate-edf6f21981cdca8f"></a> 输入的置位数必须为一，传入 `N`。 [cutlass@df18f5e4 第 411 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/swizzle_layout.hpp#L411)

## symm · `::compute_symm`

<a id="gate-4c07a25d0141e55a"></a> 以下任选一项：（`FillModeA` 必须等于 `FillMode::kLower`）；（`FillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@f3fde583 第 90 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm.h#L90)

<a id="gate-4e124a79c172f484"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm.h#L81)

<a id="gate-8afdd29c76982e29"></a> `SideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@f3fde583 第 87 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm.h#L87)

## symm · `::operator()`

<a id="gate-92ec86e1db22fcff"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm.h#L255)

<a id="gate-9e3451a0ad71a151"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 270 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm.h#L270)

## symm · `Symm`

<a id="gate-53d07eeeb5ef0d82"></a> `LayoutA`、`LayoutB` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 156 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L156)

<a id="gate-c38a24212faf4c53"></a> `LayoutA`、`LayoutB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L156)

<a id="gate-ff73607a4ee1c47c"></a> `LayoutA`、`LayoutB` 必须满足“类型相同”。 [cutlass@f3fde583 第 156 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/symm.h#L156)

<a id="gate-dfd3d3df4e7f8b66"></a> `LayoutA`、`LayoutB` 必须满足“类型相同”。 [cutlass@df18f5e4 第 156 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/symm.h#L156)

## symm_complex · `::compute_symm_complex`

<a id="gate-badd7b322b3bc6ad"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutB::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm_complex.h#L93)

<a id="gate-3edb606b87b44c42"></a> 以下任选一项：（`kFillModeA` 必须等于 `FillMode::kLower`）；（`kFillModeA` 必须等于 `FillMode::kUpper`）。 [cutlass@f3fde583 第 101 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm_complex.h#L101)

<a id="gate-781b76f6c5da0502"></a> `kSideModeA` 必须不同于 `SideMode::kInvalid`。 [cutlass@f3fde583 第 98 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm_complex.h#L98)

## symm_complex · `::operator()`

<a id="gate-0a17003d3da6d1c7"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 267 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm_complex.h#L267)

<a id="gate-8dca56590f7ea1f4"></a> 同时满足：（`LayoutA::kRank` 必须等于 `2`）；（`LayoutC::kRank` 必须等于 `2`）。 [cutlass@f3fde583 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/symm_complex.h#L302)

## tensor · `::local_partition`

<a id="gate-78998801eaac329d"></a> `Index` 必须满足整型条件。 [cute-gemm@37f3a01e 第 948 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L948)

## tensor · `MakeTensor::operator()`

<a id="gate-db3b6cdfe2ec4c61"></a> `Layout` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 331 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L331)

## tensor_fill · `TensorClearPartialFunc`

<a id="gate-4eba273c6610383d"></a> `Layout::kRank` 必须等于 `2`。 [cutlass@f3fde583 第 1251 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1251)

## tensor_impl · `::local_partition`

<a id="gate-0a6826a221bc0ba0"></a> `Index` 必须满足整型条件。 [cutlass@f3fde583 第 1083 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L1083)

<a id="gate-76fc401cc9ff1efb"></a> `Index` 必须满足整型条件。 [cutlass@df18f5e4 第 1075 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L1075)

## tensor_impl · `ArrayEngine<sparse_elem<S,T>, N>`

<a id="gate-1570cea941a90231"></a> `N` 可被 `S` 整除。 [cutlass@f3fde583 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L92)

<a id="gate-47df04f5a627e65c"></a> `N` 可被 `S` 整除。 [cutlass@df18f5e4 第 92 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L92)

## tensor_reduce · `::batch_reduce`

<a id="gate-d7002cff557a6139"></a> `src 的秩` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 69 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/algorithm/tensor_reduce.hpp#L69)

## tensor_zip · `ZipIterator::ZipIterator operator+`

<a id="gate-12b14ed57bb9e9ed"></a> `sizeof...(Index)` 必须等于 `sizeof...(Iters)`。 [cutlass@f3fde583 第 76 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_zip.hpp#L76)

## testbed_with_absmax · `TestbedWithAmax`

<a id="gate-06f752386bff488b"></a> 以下任选一项：（`GemmTestbed`、`Testbed<Gemm>` 必须满足“类型相同”）；（`GemmTestbed`、`SparseTestbed<Gemm>` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_with_absmax.h#L74)

<a id="gate-be5b8458425934b2"></a> 以下任选一项：（`GemmTestbed`、`Testbed<Gemm>` 必须满足“类型相同”）；（`GemmTestbed`、`SparseTestbed<Gemm>` 必须满足“类型相同”）。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_with_absmax.h#L74)

## tgv_gemm · `::MMA_warp`

<a id="gate-7ae36cabb7588736"></a> `CTA_N * 4` 必须小于 `TmemAllocator::Sm100TmemCapacityColumns * 4 / 2`。 [flashinfer@0cb2bc9b 第 439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L439)

## tgv_gemm · `::tgv_gemm_host`

<a id="gate-eb1438eb41a73fc4"></a> 以下任选一项：（`CTA_M` 必须等于 `64`）；（`CTA_M` 必须等于 `128`）。 [flashinfer@0cb2bc9b 第 1064 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L1064)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
