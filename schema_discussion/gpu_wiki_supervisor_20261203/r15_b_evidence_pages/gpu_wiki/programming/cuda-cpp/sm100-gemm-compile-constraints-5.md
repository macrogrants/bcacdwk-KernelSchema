# SM100 gemm · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits`

<a id="gate-f4549b5d622c6399"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1785 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1785)

<a id="gate-59fa303ef4f784d4"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2497 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2497)

<a id="gate-4d1eb7910d9c1a32"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2680 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2680)

<a id="gate-cf6d0f0e0e4eb7d9"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1332 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1332)

<a id="gate-5ffed7a633c5a74b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1407 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1407)

<a id="gate-97b05a7533b430ef"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1487 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1487)

<a id="gate-cda197599e7efd4d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1575 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1575)

<a id="gate-86c5d920117b921f"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1918 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1918)

<a id="gate-af61ca819ebd7026"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1991 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1991)

<a id="gate-b9449df203a673eb"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2071 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2071)

<a id="gate-84ce5a1e52b09196"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2159)

<a id="gate-dcf09d8a48390f7d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2594 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2594)

<a id="gate-18dbf4b1f42b57dc"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3012 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3012)

<a id="gate-005e8fb8998fefbc"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3237 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3237)

<a id="gate-c92f2de0834e4041"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3332 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3332)

<a id="gate-f83d062d15c0d51b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3714 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3714)

<a id="gate-ffbcaf35880e4198"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1299 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1299)

<a id="gate-c8f91046ec68d706"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1374 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1374)

<a id="gate-6b39bf354daf2ffe"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1709 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1709)

<a id="gate-f9110bb995e06c78"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1782 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1782)

<a id="gate-a7a0311a754d5420"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2494 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2494)

<a id="gate-a28f8657f8f9b22a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2677 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2677)

<a id="gate-206c2a6430739f16"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@f3fde583 第 3191 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3191)

<a id="gate-60fbd1a089d8bde3"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@f3fde583 第 3369 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3369)

<a id="gate-cd491f67bce0c426"></a> `a_type 的字节数` 必须等于 `2`。 [cutlass@f3fde583 第 2113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2113)

<a id="gate-a952c449587012b8"></a> `a_type 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 2025 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2025)

<a id="gate-c72d0a5f1d809246"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@f3fde583 第 2650 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2650)

<a id="gate-6c495211297454a6"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@f3fde583 第 2814 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2814)

<a id="gate-60867cd41065b974"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@f3fde583 第 3069 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3069)

<a id="gate-b175de67dc9d61f3"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@f3fde583 第 3390 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3390)

<a id="gate-0078dc4f1055b4ae"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@df18f5e4 第 2089 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2089)

<a id="gate-a1b30ae7fc60315c"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@df18f5e4 第 2317 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2317)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-1cc649d340b280f4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1685 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1685)

<a id="gate-c90352ef2db403ad"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@df18f5e4 第 1476 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1476)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-aeeeaafb25cadb66"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1722 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1722)

<a id="gate-5103eb641fa18696"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1513 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1513)

<a id="gate-2f08fd40431d0753"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1723 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1723)

<a id="gate-4e8acdb9c7dfd2f7"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1514 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1514)

<a id="gate-f451719c4f9e1cda"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1724 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1724)

<a id="gate-712b97704747a073"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1515 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1515)

<a id="gate-b0fb59433027f336"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1721 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1721)

<a id="gate-8a5f37a97ec52ddc"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1512)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_SS_SCALED<a_type, b_type, c_type, M, N, a_major, b_major, ScaleC, a_neg, b_neg>>`

<a id="gate-f746e3336cb43e60"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1881 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1881)

<a id="gate-7307092667ed0655"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@df18f5e4 第 1672 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1672)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-8cc2fd4a61e02005"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1817 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1817)

<a id="gate-189653f952e4912b"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@df18f5e4 第 1608 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1608)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-556accf77b6aca5f"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1855 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1855)

<a id="gate-b0c9bf7b5909e57e"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1646 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1646)

<a id="gate-520af4e767bb2a10"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1854 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1854)

<a id="gate-be53414932c37ff9"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1645 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1645)

<a id="gate-ab22ef91f4501eee"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1856 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1856)

<a id="gate-86189a8ae8ccf46d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1647 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1647)

<a id="gate-f37d13b8bf3ed6e5"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1853 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1853)

<a id="gate-62c8e76cfdfb7b95"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1644 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1644)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-46810d1de0d87d7a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1099 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1099)

<a id="gate-41470c4a3a98595b"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@df18f5e4 第 1066 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1066)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-2a449d76731460cc"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1136 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1136)

<a id="gate-00518c4e2737b75b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1103 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1103)

<a id="gate-413f9ab0cae0d9bc"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1137)

<a id="gate-6d459d87a112c033"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1104 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1104)

<a id="gate-28147b706ba47451"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1138 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1138)

<a id="gate-f3ff02ed3a9e5876"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1105 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1105)

<a id="gate-46d569be511dc412"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1135 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1135)

<a id="gate-b0770acbc976d414"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1102 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1102)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_SS_SCALED<a_type, b_type, c_type, M, N, a_major, b_major, ScaleC, a_neg, b_neg>>`

<a id="gate-bd7e7afdf1b28ac5"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1294 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1294)

<a id="gate-b54f99f6003d0e90"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@df18f5e4 第 1261 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1261)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>, sparse_args...>`

<a id="gate-3b1b13f8a95e253b"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1534 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1534)

<a id="gate-81c981e4ee582587"></a> `a_type 的字节数` 必须等于 `2`。 [cutlass@f3fde583 第 1529 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1529)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-42065039d5328012"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1230 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1230)

<a id="gate-9896e0504e40ace6"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@df18f5e4 第 1197 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1197)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-98157f874a1f2ed2"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1268 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1268)

<a id="gate-8313b914416018bf"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1235 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1235)

<a id="gate-40967b82da2fd91e"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1267 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1267)

<a id="gate-607081fb93980fe4"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1234 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1234)

<a id="gate-36b936b3b626a5c6"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1269 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1269)

<a id="gate-04bff82f96ccf99b"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1236 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1236)

<a id="gate-c6b66f690e7f868b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1266 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1266)

<a id="gate-fc88d8e6011e8b25"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1233 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1233)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_TS_SCALED<a_type, b_type, c_type, M, N, a_major, b_major, ScaleC, a_neg, b_neg, c_sat>>`

<a id="gate-f0788799da1d995c"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@f3fde583 第 1369 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1369)

<a id="gate-05273bbc50739ca9"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@df18f5e4 第 1336 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1336)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-be353ccf22a3a9dc"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 3127 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3127)

<a id="gate-a5d35bad55e7a77f"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@df18f5e4 第 2375 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2375)

<a id="gate-07d9edaf2e157c11"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@f3fde583 第 3133 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3133)

<a id="gate-b123f5045227d519"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@df18f5e4 第 2381 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2381)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-d5ebbf6010cb53f6"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3167 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3167)

<a id="gate-de30ce7121dda251"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2415 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2415)

<a id="gate-5e85dc7a0dd454d8"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3166)

<a id="gate-7f5876fe39f327c8"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2414 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2414)

<a id="gate-3acd1257e440ab8d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3168)

<a id="gate-58c3e614ef3b9ef3"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2416 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2416)

<a id="gate-36c3299ef1bd5db7"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3165)

<a id="gate-d7606b5e449a5b53"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2413 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2413)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>, sparse_args...>`

<a id="gate-a79c6121cd26dda5"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 2971 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2971)

<a id="gate-358ff220fbce6afc"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@f3fde583 第 2966 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2966)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-730d8ab39c61bbd1"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 2901 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2901)

<a id="gate-ed1656b3c0c5ef2b"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@df18f5e4 第 2239 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2239)

<a id="gate-0f272f991bdf194b"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@f3fde583 第 2907 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2907)

<a id="gate-1c160f687241a8f0"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@df18f5e4 第 2245 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2245)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-82c1a450f6f014bf"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2941 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2941)

<a id="gate-cebb850d11c4e81d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2279 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2279)

<a id="gate-f9c55ab074a09b1d"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2940 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2940)

<a id="gate-5f68dd17a9ba08d5"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2278 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2278)

<a id="gate-f7270dbf272a0ead"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2942 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2942)

<a id="gate-cd31ad77fa0157a0"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2280 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2280)

<a id="gate-fd329146ef081b7f"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2939 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2939)

<a id="gate-141f38de46a7f16a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2277 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2277)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`

<a id="gate-c2dc7409f39fb8eb"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@f3fde583 第 3667 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3667)

<a id="gate-32e63dfaad727fea"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@df18f5e4 第 2630 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2630)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`

<a id="gate-85fad3acc5d0c82a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@f3fde583 第 3474 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3474)

<a id="gate-9b2f204ff9d9cd4d"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@df18f5e4 第 2537 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2537)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
