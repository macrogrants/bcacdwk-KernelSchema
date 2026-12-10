# SM100 mma · 编译时的形状与类型条件（11）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-45fd811b1ae5e300"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3807 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3807)

<a id="gate-4d7b5a0079a3405d"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3808 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3808)

<a id="gate-ba86b6db83f0689c"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3805 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3805)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-ddffcd1bfd7b23af"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3834 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3834)

<a id="gate-d11f2656e026cf62"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3832 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3832)

<a id="gate-93437c814b00a91f"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 3127 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3127)

<a id="gate-a5fceffdb6b4dcad"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 3127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3127)

<a id="gate-bb6f6f376e0b5b4c"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@e8ecfad7 第 3840 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3840)

<a id="gate-0ead8b90a9a8ecae"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [hpc-ops@383b07ad 第 3838 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3838)

<a id="gate-9ab5b6b037b00290"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@147f5673 第 3133 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3133)

<a id="gate-c00a6c12498e80fc"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@71275920 第 3133 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3133)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-f48db5520b6e8e18"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3874 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3874)

<a id="gate-d61e3dacc7b2094f"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3872 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3872)

<a id="gate-9a2c592e7579e346"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3167 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3167)

<a id="gate-f9d8554b49791eca"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3167 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3167)

<a id="gate-a9d5cc6e353d7386"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3873 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3873)

<a id="gate-e5cff18c80974bbc"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3871 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3871)

<a id="gate-1b6914c22668eb13"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3166 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3166)

<a id="gate-a627671f752d999d"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3166 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3166)

<a id="gate-21fde7da235f8f20"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3875 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3875)

<a id="gate-8faa7d9fa916a229"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3873 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3873)

<a id="gate-02b203c88d841057"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3168 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3168)

<a id="gate-2b43af5acee630a9"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3168 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3168)

<a id="gate-50ff0dc336358e87"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3872 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3872)

<a id="gate-a9e94ada80218e9d"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3870 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3870)

<a id="gate-3a36a5c48138983d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3165 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3165)

<a id="gate-f9358fc8d4997f2d"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3165 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3165)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-f8c2e0fb9e607770"></a> 以下任选一项：（同时满足：（`b_major` 必须等于 `UMMA::Major::K`）；（同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）））；（同时满足：（`b_major` 必须等于 `UMMA::Major::MN`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）））。 [cutlass@e8ecfad7 第 3348 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3348)

<a id="gate-301958bef52517eb"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 3347 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3347)

<a id="gate-6eb0f58e13c921d7"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3346 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3346)

<a id="gate-30ec7ab1dcf6a6cf"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@e8ecfad7 第 3356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3356)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-58edf208a9d532b6"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3389)

<a id="gate-bb07393bceae9171"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3390 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3390)

<a id="gate-a9797a81be0287bb"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3391)

<a id="gate-fdd7e9f069b1c5a0"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3388)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>, sparse_args...>`

<a id="gate-c018ea9b20fb6639"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3679 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3679)

<a id="gate-d2a0ffb30a3228a0"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3676 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3676)

<a id="gate-0bb15b2c84d1a359"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 2971 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2971)

<a id="gate-a7936afe387e1022"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 2971 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2971)

<a id="gate-5c33da124bade69f"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@e8ecfad7 第 3674 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3674)

<a id="gate-26358686899b3cc6"></a> `a_type 的字节数` 必须等于 `1`。 [hpc-ops@383b07ad 第 3671 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3671)

<a id="gate-494dc13b00e66f84"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@147f5673 第 2966 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2966)

<a id="gate-f19e7b78e215190b"></a> `a_type 的字节数` 必须等于 `1`。 [cutlass@71275920 第 2966 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2966)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-2b4e04ddc229c1fe"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3609 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3609)

<a id="gate-27d552e63da869a5"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3606 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3606)

<a id="gate-e528f96ca0174373"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 2901 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2901)

<a id="gate-1fd54dc6b2f17992"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 2901 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2901)

<a id="gate-892c6a1dc3cb192f"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@e8ecfad7 第 3615 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3615)

<a id="gate-e2e2452f2b29866d"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [hpc-ops@383b07ad 第 3612 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3612)

<a id="gate-af165ec06e18fd58"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@147f5673 第 2907 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2907)

<a id="gate-7059379ba50434cf"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@71275920 第 2907 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2907)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_F8F6F4_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-9ab8af421eb2ec24"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3649 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3649)

<a id="gate-051510556c2bd8a9"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3646 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3646)

<a id="gate-515d920f3b71342c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2941 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2941)

<a id="gate-078aa23321f3c536"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2941 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2941)

<a id="gate-20acc5709e42a593"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3648 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3648)

<a id="gate-ea97895e7fe38b1b"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3645 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3645)

<a id="gate-67e629f9eb9f79a4"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2940 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2940)

<a id="gate-bcaa120201a54e87"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2940 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2940)

<a id="gate-6e1c2895c22d78a0"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3650 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3650)

<a id="gate-7c15ad0b588c2a5d"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3647 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3647)

<a id="gate-e8d3e5c4ecc2dddb"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2942 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2942)

<a id="gate-81e7279b9ab8830c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2942 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2942)

<a id="gate-099f69c2938bc49b"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3647 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3647)

<a id="gate-23318c8867b01e26"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3644 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3644)

<a id="gate-a03bd2fe9d773b92"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2939 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2939)

<a id="gate-d516d2176f9e2676"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2939 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2939)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`

<a id="gate-b9d3e9c61410d5eb"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@e8ecfad7 第 4374 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4374)

<a id="gate-3b2b1a7d04cfe9a4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [hpc-ops@383b07ad 第 4372 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4372)

<a id="gate-82811b7da325964f"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@147f5673 第 3667 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3667)

<a id="gate-1bb8f52cfc83554a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@71275920 第 3667 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3667)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`

<a id="gate-8e23594736f28af6"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@e8ecfad7 第 4181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4181)

<a id="gate-7dca380c4ec55128"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [hpc-ops@383b07ad 第 4179 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4179)

<a id="gate-0ce1aecc762c11cc"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@147f5673 第 3474 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3474)

<a id="gate-148265e25f898a6f"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `4`）；（`sizeof_bits_v<b_type>` 必须等于 `4`）。 [cutlass@71275920 第 3474 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3474)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-d54e35e4ffdb7cc6"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4232 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4232)

<a id="gate-177f517563da1147"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4230 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4230)

<a id="gate-751782fbea0d6733"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3525 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3525)

<a id="gate-1aa9b3f7fd8530f1"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3525 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3525)

<a id="gate-fdbd125d0ad76b4e"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4233)

<a id="gate-9e46dd61c79c54ff"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4231 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4231)

<a id="gate-d73ab503e7b9da51"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3526 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3526)

<a id="gate-80656ecfa55bebf9"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 3526 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3526)

<a id="gate-902f3bef91b8e284"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4234)

<a id="gate-3796f303bea5ed0d"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4232 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4232)

<a id="gate-ca6dfe4b9f882146"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3527 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3527)

<a id="gate-c6f6d54c3f78a384"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3527 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3527)

<a id="gate-1cf0b1fad89ae3d9"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 4231 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4231)

<a id="gate-bd52c001f6268b30"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 4229 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4229)

<a id="gate-2aa7879d60ed6054"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 3524 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3524)

<a id="gate-c8ba5c8e1bc020af"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 3524 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3524)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF8F6F4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-ad25d49d1d5f272a"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3989 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3989)

<a id="gate-b60e3a37586bc107"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3987 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3987)

<a id="gate-7993d91056e26ea6"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 3282 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3282)

<a id="gate-b52fed0e6d70bb3a"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 3282 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3282)

<a id="gate-36823c094d650c8a"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@e8ecfad7 第 4004 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4004)

<a id="gate-004b613392d0a6fe"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [hpc-ops@383b07ad 第 4002 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4002)

<a id="gate-987568a281d7d16e"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@147f5673 第 3297 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3297)

<a id="gate-77d823606f22454f"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@71275920 第 3297 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3297)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-d5a246e637e7c8e4"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@e8ecfad7 第 3418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3418)

<a id="gate-bab9b75520ec49c2"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [hpc-ops@383b07ad 第 3415 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3415)

<a id="gate-b167c83ababff790"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@147f5673 第 2710 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2710)

<a id="gate-0e8c2684a3182c73"></a> 同时满足：（`sizeof_bits_v<a_type>` 最大为 `8`）；（`sizeof_bits_v<b_type>` 最大为 `8`）。 [cutlass@71275920 第 2710 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2710)

<a id="gate-c5221e29364c8027"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@e8ecfad7 第 3430 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3430)

<a id="gate-0c611b2f6be8d5a4"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [hpc-ops@383b07ad 第 3427 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3427)

<a id="gate-2771f40df24c87ae"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@147f5673 第 2722 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2722)

<a id="gate-1756410a4ba607f4"></a> 同时满足：（`sizeof_bits_v<ValTypeA>` 最大为 `sizeof_bits_v<uint8_t>`）；（`sizeof_bits_v<ValTypeB>` 最大为 `sizeof_bits_v<uint8_t>`）。 [cutlass@71275920 第 2722 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2722)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-1cfe7648250f5b69"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3467 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3467)

<a id="gate-cc74f175e4af7e7f"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3464 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3464)

<a id="gate-02eb9afb789d7a5f"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2759 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2759)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
