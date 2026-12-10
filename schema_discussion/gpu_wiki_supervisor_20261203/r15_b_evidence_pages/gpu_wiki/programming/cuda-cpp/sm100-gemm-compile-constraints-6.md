# SM100 gemm · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-7a14adc46803b7db"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3525 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3525)

<a id="gate-e39b4c9fe52f82c3"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2588 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2588)

<a id="gate-2d6f1e1c32e69ab9"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 3526 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3526)

<a id="gate-a0dfdc1b579fce80"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2589 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2589)

<a id="gate-cb8da530f2f746b4"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3527 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3527)

<a id="gate-c444388b6d53031c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2590 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2590)

<a id="gate-d06eccbf23a09809"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 3524 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3524)

<a id="gate-899f4803d4628875"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2587 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2587)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF8F6F4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-fbb35e7acdd77ab3"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 3282 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3282)

<a id="gate-3a9c1b37f4418db1"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@df18f5e4 第 2444 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2444)

<a id="gate-a07d746ae1754727"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@f3fde583 第 3297 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3297)

<a id="gate-3c43f155f22445f9"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@df18f5e4 第 2459 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2459)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-4e5ccfe370bb741a"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@f3fde583 第 2710 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2710)

<a id="gate-9f705ee152e2fa57"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@df18f5e4 第 2149 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2149)

<a id="gate-db91fb6148b8370e"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@f3fde583 第 2722 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2722)

<a id="gate-094fdaedfb4e1eb4"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@df18f5e4 第 2161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2161)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-cc52d55b443e249e"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2759 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2759)

<a id="gate-c4fd806d62254092"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2198 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2198)

<a id="gate-8f06260e2dc1baa6"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2760 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2760)

<a id="gate-3467db3f7f543f8e"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2199 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2199)

<a id="gate-8b5a17c4c6a0cd95"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2761 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2761)

<a id="gate-208997ac46a28eed"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2200 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2200)

<a id="gate-ee54ea5e83ee6bc4"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2758 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2758)

<a id="gate-aff123063f2879e0"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2197 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2197)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>>`

<a id="gate-c54167703d832fa4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@f3fde583 第 2420 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2420)

<a id="gate-3095c3984ccaad57"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@df18f5e4 第 1947 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1947)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>>::mma_unpack`

<a id="gate-7a0a694a9fcc2226"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2457 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2457)

<a id="gate-8e6d1f505e98fd43"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1984 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1984)

<a id="gate-80c52d16160208f8"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2458 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2458)

<a id="gate-b2fca9e69d92808a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1985 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1985)

<a id="gate-980e71f23b416282"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2459 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2459)

<a id="gate-ada1cceb23b88c60"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1986 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1986)

<a id="gate-adafda1567d0eaca"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2456 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2456)

<a id="gate-5ab3e8a4e8d895b9"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1983 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1983)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>, sparse_args...>`

<a id="gate-3c9ae688a2332b8c"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@f3fde583 第 2553 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2553)

<a id="gate-55f9e45c96772654"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@f3fde583 第 2548 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2548)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-7affb9d599bec405"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@f3fde583 第 2485 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2485)

<a id="gate-9764ec7cf93cf89d"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@df18f5e4 第 2012 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2012)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-b5caf73ecf0b007b"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2523 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2523)

<a id="gate-31b427d0e1c6acd0"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 2050 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2050)

<a id="gate-61d9b5fd7e07b6b9"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2522 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2522)

<a id="gate-790ca6a9eca30559"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2049 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2049)

<a id="gate-2fbc167d620f9d64"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2524 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2524)

<a id="gate-865b1c0b609fdf4a"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2051 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2051)

<a id="gate-15f616a33faffd67"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2521 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2521)

<a id="gate-3256e7a74c4b505f"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 2048 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2048)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_SS<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>>`

<a id="gate-0bfa93bbe6bb70a4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@f3fde583 第 2203 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2203)

<a id="gate-83ebd6b5c73f99a6"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@df18f5e4 第 1818 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1818)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_SS<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>>::mma_unpack`

<a id="gate-108136d2aa17bcf0"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2240 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2240)

<a id="gate-715f4b7cda7f7e44"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1855 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1855)

<a id="gate-9da1c3937d21f1b6"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2241)

<a id="gate-f368ded6b1c9ac44"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1856 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1856)

<a id="gate-8f9bd794af5b96bb"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2242 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2242)

<a id="gate-c05029b0fe27c90c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1857 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1857)

<a id="gate-fca1fd77df3a64ac"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2239 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2239)

<a id="gate-184ee1fd9e198a2c"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1854 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1854)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>, sparse_args...>`

<a id="gate-80967de32e206902"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@f3fde583 第 2336 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2336)

<a id="gate-c016a6d1491aadcc"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@f3fde583 第 2331 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2331)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>, sparse_args...>::mma_unpack`

<a id="gate-714670348c9791fc"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2378 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2378)

<a id="gate-de719bc48185f573"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2379 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2379)

<a id="gate-2a0524417670da72"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@f3fde583 第 2375 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2375)

<a id="gate-a55fe97b888a9243"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2380 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2380)

<a id="gate-812687fdb33021fc"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2377 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2377)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-17785063c5c952e1"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@f3fde583 第 2268 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2268)

<a id="gate-a5f83d1302366d6a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@df18f5e4 第 1883 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1883)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-9443edf03c96feab"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 2306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2306)

<a id="gate-7da76d21dba587e1"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1921 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1921)

<a id="gate-260d3026e0545d31"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2305 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2305)

<a id="gate-79b10539be427448"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1920 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1920)

<a id="gate-401695484b0fd641"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2307 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2307)

<a id="gate-462c8d537cf913c0"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1922 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1922)

<a id="gate-ecf2d7a3f7402e38"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 2304 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2304)

<a id="gate-9e9b495abcf97ffa"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1919 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1919)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-98e5d7ea4d7ce22f"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@f3fde583 第 1620 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1620)

<a id="gate-ef28ab90e683da2f"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@df18f5e4 第 1411 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1411)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-f9509a6b7d920868"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1657 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1657)

<a id="gate-8b71229955e1b36c"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1448 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1448)

<a id="gate-c80d4e3cd038775d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1658 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1658)

<a id="gate-aa576d178f126c64"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1449 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1449)

<a id="gate-10115746815c7196"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1659 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1659)

<a id="gate-afbb9c2e0deb8084"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1450 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1450)

<a id="gate-6ce8389cb6b0bf9b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1656 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1656)

<a id="gate-63159afacd1a8540"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1447 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1447)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-5c5dd375203cf96a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@f3fde583 第 1751 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1751)

<a id="gate-dc11d4ba7e73e0be"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@df18f5e4 第 1542 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1542)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-720cffd9645d1118"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1789 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1789)

<a id="gate-91a04cae0f4e061d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1580 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1580)

<a id="gate-afddaf192ccec780"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1788 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1788)

<a id="gate-2d19538739a14e68"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1579 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1579)

<a id="gate-48c0706ccdcd6f38"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1790 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1790)

<a id="gate-6d198fe7a8ba97bf"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1581 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1581)

<a id="gate-55a5bad172aa9087"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1787 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1787)

<a id="gate-cd9f2ebeac8a3ebf"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1578 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1578)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-31092c457d35a3e8"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@f3fde583 第 1035 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1035)

<a id="gate-282df3c92f002f98"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@df18f5e4 第 1002 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1002)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-374da831c380c21a"></a> `TA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1072 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1072)

<a id="gate-eea100e9bb30697b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1039 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1039)

<a id="gate-2ef3d6e3b8260d45"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1073 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1073)

<a id="gate-455476ab6a24c5d1"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1040 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1040)

<a id="gate-795cba747fe31f6b"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1074 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1074)

<a id="gate-aea04d749557be16"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1041 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1041)

<a id="gate-ceb5a9ea265117c7"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1071 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1071)

<a id="gate-58119b11a139568c"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1038 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1038)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>, sparse_args...>`

<a id="gate-d50559b10d9996e8"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@f3fde583 第 1446 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1446)

<a id="gate-63d2c3909f84d3bf"></a> `a_type 的字节数` 必须等于 `4`。 [cutlass@f3fde583 第 1441 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1441)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-b4f4bc4d41085fe1"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@f3fde583 第 1164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1164)

<a id="gate-eae438f93abad398"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@df18f5e4 第 1131 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1131)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-70b159dbbe465efe"></a> `TB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 1202 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1202)

<a id="gate-b81dd9b67491c195"></a> `TB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 1169 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1169)

<a id="gate-6eafb124d0b976b0"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1201)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
