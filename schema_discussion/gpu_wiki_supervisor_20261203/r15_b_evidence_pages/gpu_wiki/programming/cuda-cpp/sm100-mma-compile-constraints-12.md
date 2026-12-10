# SM100 mma · 编译时的形状与类型条件（12）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-a8b4bc59b9f5de42"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2759 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2759)

<a id="gate-442ab29a50e051db"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3468 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3468)

<a id="gate-e94f86b2f1f9060e"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3465 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3465)

<a id="gate-b7655bd1758f9715"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2760 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2760)

<a id="gate-56924b87fd1dc0e4"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2760 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2760)

<a id="gate-715815a3175548fd"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3469 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3469)

<a id="gate-cac0f2e8c383599a"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3466 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3466)

<a id="gate-fd99491cb2b20e45"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2761 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2761)

<a id="gate-23f08a3df2b8efe9"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2761 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2761)

<a id="gate-457493f9d4171ba9"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3466 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3466)

<a id="gate-be179622bb592b55"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3463 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3463)

<a id="gate-d7a9a3fc2f36e64e"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2758 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2758)

<a id="gate-f4dc2cf5110c88ae"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2758 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2758)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>>`

<a id="gate-21d19408382386c8"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@e8ecfad7 第 3129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3129)

<a id="gate-58bcd7bc0f2cb7bd"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [hpc-ops@383b07ad 第 3125 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3125)

<a id="gate-9032759804a7daab"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@147f5673 第 2420 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2420)

<a id="gate-c68cd9dc807196bf"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@71275920 第 2420 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2420)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>>::mma_unpack`

<a id="gate-1fecafe528ac63f1"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3166)

<a id="gate-26745a139e97a830"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3162 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3162)

<a id="gate-b363ec8c4f09739b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2457 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2457)

<a id="gate-0c54479b859dceb3"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2457 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2457)

<a id="gate-a86094601bc9b4d4"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3167 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3167)

<a id="gate-866b82c0bacd92e2"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3163 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3163)

<a id="gate-d4d033645b3cdf12"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2458 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2458)

<a id="gate-896d39eef266208a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2458 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2458)

<a id="gate-564e137a96eec2be"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3168)

<a id="gate-d9281940388ce6d8"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3164 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3164)

<a id="gate-5913237c7f1149cc"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2459 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2459)

<a id="gate-fa02e33c14c4ee9f"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2459 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2459)

<a id="gate-2726aaf5d5d963ab"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3165)

<a id="gate-8aa2281a8ed6abf2"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3161 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3161)

<a id="gate-fa122570554dcdf9"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2456 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2456)

<a id="gate-e035904116cd4096"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2456 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2456)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>, sparse_args...>`

<a id="gate-6c6d1b2e4d364a78"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@e8ecfad7 第 3262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3262)

<a id="gate-b7ca89acb76f0df6"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [hpc-ops@383b07ad 第 3258 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3258)

<a id="gate-c8cf05c46f3aa531"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@147f5673 第 2553 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2553)

<a id="gate-72852b7e2c8e6e63"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@71275920 第 2553 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2553)

<a id="gate-a1f2a7fc775624a6"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@e8ecfad7 第 3257 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3257)

<a id="gate-3e41f3f3c31a5af3"></a> `a_type 的字节数` 必须等于 `1`。 [hpc-ops@383b07ad 第 3253 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3253)

<a id="gate-27a67b16b8fb4e2c"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@147f5673 第 2548 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2548)

<a id="gate-9927f0acde2d62d5"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@71275920 第 2548 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2548)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-5e568083c2801473"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@e8ecfad7 第 3194 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3194)

<a id="gate-56a9735f04643755"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [hpc-ops@383b07ad 第 3190 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3190)

<a id="gate-f19e11c4d0b2ad93"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@147f5673 第 2485 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2485)

<a id="gate-6492613b54b1ff0f"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@71275920 第 2485 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2485)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-f1b9087156476ce5"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3232)

<a id="gate-df689b846b20e388"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3228 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3228)

<a id="gate-ebf37f125415efe7"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2523 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2523)

<a id="gate-174bf45c81f0a898"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2523 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2523)

<a id="gate-5803d09177a0bfaf"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3231)

<a id="gate-0d481beed916680e"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3227 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3227)

<a id="gate-f1aad98ba74c8f24"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2522 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2522)

<a id="gate-76cd9d514dbe9d8e"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2522 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2522)

<a id="gate-0dc53aa76951fa0b"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3233)

<a id="gate-17155ab99c1909e9"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3229 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3229)

<a id="gate-007dc5722e176a0c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2524 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2524)

<a id="gate-d74ce5111808162b"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2524 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2524)

<a id="gate-857c24c66df4c90f"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3230)

<a id="gate-354f13c4f68ad8bf"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3226 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3226)

<a id="gate-7a285195873016c7"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2521 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2521)

<a id="gate-4ee85130eeaccd0c"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2521 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2521)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_SS<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>>`

<a id="gate-6fe380aea1243db8"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@e8ecfad7 第 2912 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2912)

<a id="gate-15ac74804349499d"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [hpc-ops@383b07ad 第 2908 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2908)

<a id="gate-66d3e171057ea664"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@147f5673 第 2203 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2203)

<a id="gate-a8366c17e4121084"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@71275920 第 2203 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2203)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_SS<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>>::mma_unpack`

<a id="gate-6dc9ac2ff1a147c0"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2949 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2949)

<a id="gate-7c522c817af7c2d3"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2945 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2945)

<a id="gate-48f6c284a263eaf7"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2240 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2240)

<a id="gate-c55c741e7f806964"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2240 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2240)

<a id="gate-16aa6ea0c0a9e321"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2950 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2950)

<a id="gate-67fdb3ae218831ff"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2946 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2946)

<a id="gate-8cfad2172eb73740"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2241 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2241)

<a id="gate-d096db0e16d72877"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2241 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2241)

<a id="gate-2325159ebaf8da7b"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2951 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2951)

<a id="gate-cde16c2043cf6c47"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2947 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2947)

<a id="gate-b160c9288d284aed"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2242 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2242)

<a id="gate-4e2c625697fcb8d6"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2242 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2242)

<a id="gate-cfcdbf73c76655db"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2948 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2948)

<a id="gate-5cbd1c6e93a3bddc"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2944 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2944)

<a id="gate-5ff60d8708aca67b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2239 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2239)

<a id="gate-fff59a6acb6be020"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2239 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2239)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>, sparse_args...>`

<a id="gate-baf72ab853005c2c"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@e8ecfad7 第 3045 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3045)

<a id="gate-fb927b16398a58b9"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [hpc-ops@383b07ad 第 3041 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3041)

<a id="gate-9751bee4723e4668"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@147f5673 第 2336 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2336)

<a id="gate-22c87f3fc2bed7b2"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@71275920 第 2336 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2336)

<a id="gate-72feab7f32ba70b2"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@e8ecfad7 第 3040 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3040)

<a id="gate-e3f85d0f1d5a1c6a"></a> `a_type 的字节数` 必须等于 `1`。 [hpc-ops@383b07ad 第 3036 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3036)

<a id="gate-84cbaec8c1f8ca7b"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@147f5673 第 2331 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2331)

<a id="gate-84ebe0f9af5f4ce8"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@71275920 第 2331 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2331)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, c_sat>, sparse_args...>::mma_unpack`

<a id="gate-d39480688488ab22"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3087 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3087)

<a id="gate-d4d4aea86b078d78"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3083 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3083)

<a id="gate-00f7d3431b704579"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2378 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2378)

<a id="gate-156a3e6767825934"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2378 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2378)

<a id="gate-b1be25e8a6b5d918"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3088 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3088)

<a id="gate-864b8fc3dff6859a"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3084 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3084)

<a id="gate-35b609e403733eb2"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2379 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2379)

<a id="gate-e8f7289d7f15730c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2379 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2379)

<a id="gate-3037980e34a8037f"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 3084 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3084)

<a id="gate-de28cea96045240b"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 3080 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3080)

<a id="gate-65b50d3c88a7efac"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@147f5673 第 2375 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2375)

<a id="gate-746d9664f55def4c"></a> `cute::tuple<sparse_args...>`、`cute::tuple<uint32_t>` 必须满足“类型相同”。 [cutlass@71275920 第 2375 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2375)

<a id="gate-d00e8433556a3232"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3089 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3089)

<a id="gate-e3e13f87446f438b"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3085 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3085)

<a id="gate-4aca8e81b13c0e07"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2380 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2380)

<a id="gate-10d74bb3503004f5"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2380 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2380)

<a id="gate-f5b269f74e1cde5d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3086 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3086)

<a id="gate-c7d455efc9ee4ef1"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3082 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3082)

<a id="gate-8cade84878d136bc"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2377 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2377)

<a id="gate-ccc6ea5267edcc28"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2377 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2377)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-2b01e0e58c87ab35"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@e8ecfad7 第 2977 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2977)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
