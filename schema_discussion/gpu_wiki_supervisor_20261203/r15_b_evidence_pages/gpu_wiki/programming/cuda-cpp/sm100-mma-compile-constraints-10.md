# SM100 mma · 编译时的形状与类型条件（10）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits`

<a id="gate-c95997b25e66ff06"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@147f5673 第 3390 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3390)

<a id="gate-a9dd9daf97f86ad3"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@71275920 第 2650 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2650)

<a id="gate-ed97eb96d6700385"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@71275920 第 2814 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2814)

<a id="gate-836488c3680c3856"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@71275920 第 3069 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3069)

<a id="gate-2ba60b84846662ef"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@71275920 第 3390 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3390)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-116f7675b59dc47e"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 2042 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2042)

<a id="gate-21a7257942e2ff30"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 2038 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2038)

<a id="gate-e5112a6e03482506"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1685 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1685)

<a id="gate-18a40a9707501153"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1685 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1685)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-809cf7dd9b2703d5"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2079 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2079)

<a id="gate-0200a4449cf6a18f"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2075 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2075)

<a id="gate-e317716b82730320"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1722 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1722)

<a id="gate-73195fde6011fc9c"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 1722 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1722)

<a id="gate-45ecb41a46dee958"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2080 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2080)

<a id="gate-5353787e14b4849f"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2076 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2076)

<a id="gate-c08f0442120319dc"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1723 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1723)

<a id="gate-82f0a7712087110e"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1723 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1723)

<a id="gate-179d5f5223247e8c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2081 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2081)

<a id="gate-d0dbe7d7935a0cc4"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2077 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2077)

<a id="gate-5163f3d0f6bf6795"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1724 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1724)

<a id="gate-a668f6377958d9af"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1724 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1724)

<a id="gate-1d03717d747c0982"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2078 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2078)

<a id="gate-266f8c61e68b0aa0"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2074 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2074)

<a id="gate-f91f553c883ad191"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1721 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1721)

<a id="gate-16ae86cf2d30c441"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1721 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1721)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_SS_SCALED<a_type, b_type, c_type, M, N, a_major, b_major, ScaleC, a_neg, b_neg>>`

<a id="gate-f9d1bd828f26a1e1"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 2238 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2238)

<a id="gate-144573aab7d08192"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 2234 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2234)

<a id="gate-cb37655d96f674b4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1881 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1881)

<a id="gate-6d503de2ff2ad409"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1881 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1881)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-7989b62bddff92bc"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 2174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2174)

<a id="gate-40f5f6c425038baf"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 2170 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2170)

<a id="gate-c784d335e1102426"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1817 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1817)

<a id="gate-1d4ce55c47f604cf"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1817 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1817)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-56997bf9ea766b8c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2212)

<a id="gate-e58dafb2c4d681a0"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2208 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2208)

<a id="gate-66b0facbb6036e2d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1855 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1855)

<a id="gate-b01baf3c0e7859ba"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1855 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1855)

<a id="gate-39c3d0be38302a46"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2211)

<a id="gate-8e342bdd574e4965"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2207 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2207)

<a id="gate-31cb69c964d7ad0f"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1854 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1854)

<a id="gate-6c62192cef5ae231"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1854 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1854)

<a id="gate-38508c665ca11135"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2213)

<a id="gate-d37b7374d1dbf770"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2209 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2209)

<a id="gate-1986f5a56ae68bd3"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1856 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1856)

<a id="gate-eb7a31d2c837d8f2"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1856 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1856)

<a id="gate-7e7cfa6281ceaa45"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2210)

<a id="gate-33dc8d461a8099ba"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2206 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2206)

<a id="gate-729f7f87ef3394e6"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1853 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1853)

<a id="gate-6b998c4f93d87e1f"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1853 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1853)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-7048be4e453498c2"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 1103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1103)

<a id="gate-1312e70930415293"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 1099 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1099)

<a id="gate-0e90a81c8ce13235"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1099 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1099)

<a id="gate-0c774073a107d21c"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1099 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1099)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-544073a9538a962a"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1140)

<a id="gate-afdff7cb8d528792"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1136 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1136)

<a id="gate-fbcae4e18007ff75"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1136 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1136)

<a id="gate-7384b732176a49e9"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 1136 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1136)

<a id="gate-5b4d5c2e3a991430"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1141)

<a id="gate-3b32c51186c7f6fb"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1137 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1137)

<a id="gate-ddb263e3e187a17a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1137 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1137)

<a id="gate-7bb1b24e480d278c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1137 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1137)

<a id="gate-11dcc8cff4b8f38d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1142)

<a id="gate-8144c54c24cc9b03"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1138 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1138)

<a id="gate-af5e4670d709958c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1138 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1138)

<a id="gate-32b61cb17ab3e4a8"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1138 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1138)

<a id="gate-1adff8b7fa79f27a"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1139)

<a id="gate-c98707c31fc090a1"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1135)

<a id="gate-ad998099d6ed14bf"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1135 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1135)

<a id="gate-68d9c42424248fd3"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1135 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1135)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_SS_SCALED<a_type, b_type, c_type, M, N, a_major, b_major, ScaleC, a_neg, b_neg>>`

<a id="gate-5eafcea5cd649c89"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 1298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1298)

<a id="gate-c410f589cf410b72"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 1294 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1294)

<a id="gate-0741266dd429ca89"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1294 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1294)

<a id="gate-11a2025f2684ba48"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1294 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1294)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>, sparse_args...>`

<a id="gate-7de3cdafd269a2d4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 1815 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1815)

<a id="gate-53236ef49575cca9"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 1811 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1811)

<a id="gate-9fa2b861edf03a12"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1534 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1534)

<a id="gate-08b664dfc2fa7e28"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1534 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1534)

<a id="gate-dd6157377d941c08"></a> `a_type 的字节数` 必须等于 `2`。 [cutlass@e8ecfad7 第 1810 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1810)

<a id="gate-37197ff61c581fb3"></a> `a_type 的字节数` 必须等于 `2`。 [hpc-ops@383b07ad 第 1806 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1806)

<a id="gate-98abcf1fcbe5644f"></a> `a_type 的字节数` 必须等于 `2`。 [cutlass@147f5673 第 1529 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1529)

<a id="gate-1a44dd80a4f343db"></a> `a_type 的字节数` 必须等于 `2`。 [cutlass@71275920 第 1529 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1529)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-9286bcff8730b86d"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 1234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1234)

<a id="gate-648e339f7af9b35b"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 1230 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1230)

<a id="gate-1db226236ec9765e"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1230 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1230)

<a id="gate-d1b68af7d2dd1128"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1230 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1230)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-e656c87451303f83"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1272 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1272)

<a id="gate-16df58a0358089e2"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1268 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1268)

<a id="gate-c98695270d382d31"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1268 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1268)

<a id="gate-11ecbf482194ff1b"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1268 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1268)

<a id="gate-40ae5d4d799f6d75"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1271 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1271)

<a id="gate-b582cf432523a80c"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1267 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1267)

<a id="gate-f1e12a4ffa1bb019"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1267 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1267)

<a id="gate-17c771cda41276c8"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1267 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1267)

<a id="gate-cca7e0a8a7bf9b00"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1273 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1273)

<a id="gate-80eb31a059a9cdbf"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1269 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1269)

<a id="gate-bcfa3870aa40bc44"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1269 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1269)

<a id="gate-4bab6ac89cf7ac74"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1269 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1269)

<a id="gate-089a0d786986507d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1270 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1270)

<a id="gate-7fccd7cfacbef405"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1266 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1266)

<a id="gate-960225a752e2524e"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1266 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1266)

<a id="gate-26d1d2306979b600"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1266 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1266)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F16BF16_TS_SCALED<a_type, b_type, c_type, M, N, a_major, b_major, ScaleC, a_neg, b_neg, c_sat>>`

<a id="gate-f3eb24c1f5f0c2db"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@e8ecfad7 第 1553 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1553)

<a id="gate-6e231b89cd6d879d"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [hpc-ops@383b07ad 第 1549 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1549)

<a id="gate-652f1be18309b198"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@147f5673 第 1369 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1369)

<a id="gate-c0037488ea6275d6"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `16`）。 [cutlass@71275920 第 1369 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1369)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-f99cdc909e83484c"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）））。 [cutlass@e8ecfad7 第 3765 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3765)

<a id="gate-1bdf2f87cfa32be1"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 3764 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3764)

<a id="gate-5fafb47f49332ccb"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3763 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3763)

<a id="gate-0cb15e56f1a9860d"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@e8ecfad7 第 3774 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3774)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-51db98097f3a5ef7"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3806 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3806)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
