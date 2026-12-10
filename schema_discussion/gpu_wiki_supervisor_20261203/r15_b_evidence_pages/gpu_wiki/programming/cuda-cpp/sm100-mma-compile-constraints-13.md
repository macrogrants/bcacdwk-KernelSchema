# SM100 mma · 编译时的形状与类型条件（13）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-f80d0ac126273ef4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [hpc-ops@383b07ad 第 2973 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2973)

<a id="gate-250316a3231c52d3"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@147f5673 第 2268 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2268)

<a id="gate-d8caae4f2c524859"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `8`）。 [cutlass@71275920 第 2268 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2268)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_S8_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-1158b82aa8de4a07"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3015 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3015)

<a id="gate-1ffc2f1d9448f291"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3011 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3011)

<a id="gate-de08934ceadcdc88"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2306 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2306)

<a id="gate-78ff9a4093102a55"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 2306 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2306)

<a id="gate-f6bb3b15a08841f1"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3014 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3014)

<a id="gate-046d5d47f25e8f39"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3010 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3010)

<a id="gate-8906ed951c371b0c"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2305 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2305)

<a id="gate-130db8c1a399e6de"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2305 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2305)

<a id="gate-9b8b8bb024bbdfb2"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3016 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3016)

<a id="gate-142813e99b2eefe9"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3012 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3012)

<a id="gate-caeb12c52edc3bf2"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2307 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2307)

<a id="gate-3b2fbd9f27da02bf"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2307 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2307)

<a id="gate-7daf0de744004f34"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 3013 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3013)

<a id="gate-ad4f23d102e5ded6"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 3009 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3009)

<a id="gate-aee4746f40e840ca"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 2304 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2304)

<a id="gate-753f800761402f20"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 2304 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2304)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-df798fa3fecc18a4"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@e8ecfad7 第 1977 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1977)

<a id="gate-792f2b177f200cfc"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [hpc-ops@383b07ad 第 1973 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1973)

<a id="gate-f73440b1820de54e"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@147f5673 第 1620 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1620)

<a id="gate-e7e5c8f5446d3bcb"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@71275920 第 1620 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1620)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-6d7550fb56dca544"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2014 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2014)

<a id="gate-124f6abf14de66a8"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2010 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2010)

<a id="gate-0d35de4da2bf814f"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1657 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1657)

<a id="gate-1bf1e41529954e29"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 1657 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1657)

<a id="gate-c11eae0e527a9d6f"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2015 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2015)

<a id="gate-06896a1efc6093a8"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2011 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2011)

<a id="gate-ec8f6c893892fbc6"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1658 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1658)

<a id="gate-0a8da01e55e40d29"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1658 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1658)

<a id="gate-fcdaf5d0cb2015ff"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2016 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2016)

<a id="gate-b6e1af76784efada"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2012 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2012)

<a id="gate-c000f2e8301d3eb2"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1659 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1659)

<a id="gate-5f33d0c9a8a5bef4"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1659 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1659)

<a id="gate-4be4f87e14712a23"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2013 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2013)

<a id="gate-e931b941cdefa91a"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2009 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2009)

<a id="gate-f82d8cb92ea5da68"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1656 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1656)

<a id="gate-209ce8dae1d601a9"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1656 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1656)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-e2b1a9194546d1df"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@e8ecfad7 第 2108 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2108)

<a id="gate-28d271565b47f663"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [hpc-ops@383b07ad 第 2104 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2104)

<a id="gate-172b4afbda93038c"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@147f5673 第 1751 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1751)

<a id="gate-6ac00ee24e586aef"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@71275920 第 1751 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1751)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-4acc084e883966e7"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2146)

<a id="gate-40677ec66c192a4e"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2142 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2142)

<a id="gate-89b32294d5370f76"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1789 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1789)

<a id="gate-e41b196d91282868"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1789 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1789)

<a id="gate-8fe092552dc7005d"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2145)

<a id="gate-b48f7389448e2c89"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2141 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2141)

<a id="gate-4a0322119b66603e"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1788 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1788)

<a id="gate-c48defa303586268"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1788 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1788)

<a id="gate-255c22a1f15e9b1c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2147 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2147)

<a id="gate-728a7f1fe984a436"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2143 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2143)

<a id="gate-ca13b7137d8c3bc3"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1790 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1790)

<a id="gate-03fb47b20343398c"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1790 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1790)

<a id="gate-e63e665066c18ac0"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 2144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2144)

<a id="gate-a7840bcaa4bc471e"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 2140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2140)

<a id="gate-4df0bb669edfc624"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1787 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1787)

<a id="gate-1db0c0934690876e"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1787 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1787)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_TS_INTERLEAVED_CF32CTF32CTF32CF32_TN< M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-ed8bd5c5192bd450"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 2866 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2866)

<a id="gate-bde35fbcc9f18335"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 2862 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2862)

<a id="gate-7252518980a008fe"></a> `b_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 2867 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2867)

<a id="gate-d7d3b5e653eaaf6d"></a> `b_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 2863 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2863)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_2x1SM_TS_SCALED<a_type, b_type, c_type, M, N, a_major, b_major, ScaleC, a_neg, b_neg, c_sat>>`

<a id="gate-d5a3c295cbc7b39c"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@e8ecfad7 第 2407 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2407)

<a id="gate-3beaead6be93cee6"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [hpc-ops@383b07ad 第 2403 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2403)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>`

<a id="gate-d13e62a0c1dcc627"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@e8ecfad7 第 1039 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1039)

<a id="gate-e4d166a4e4b2b257"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [hpc-ops@383b07ad 第 1035 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1035)

<a id="gate-27ee9a371e5c6fef"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@147f5673 第 1035 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1035)

<a id="gate-3ef316f91881f910"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@71275920 第 1035 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1035)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_SS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>>::mma_unpack`

<a id="gate-7b40dc810568dac9"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1076 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1076)

<a id="gate-06ba956c5a563dfd"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1072 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1072)

<a id="gate-bb9fb5743734b707"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1072 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1072)

<a id="gate-1bd42056a369147b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 1072 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1072)

<a id="gate-e88864967f9da10d"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1077 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1077)

<a id="gate-7cc100b99724fa3e"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1073 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1073)

<a id="gate-14ed08612e9d7aae"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1073 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1073)

<a id="gate-ef22565445d8c099"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1073 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1073)

<a id="gate-8592a6b143aa5c58"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1078 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1078)

<a id="gate-969de8b5dc57acc2"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1074 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1074)

<a id="gate-b0c46de9e6db5754"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1074 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1074)

<a id="gate-5af26045e76a2003"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1074 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1074)

<a id="gate-c590da5069ff6de3"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1075 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1075)

<a id="gate-0dfc3d07cea7d8af"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1071 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1071)

<a id="gate-883b97f18f98242c"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1071 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1071)

<a id="gate-94a34a8f9358d5fd"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1071 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1071)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_SS_SPARSE<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg>, sparse_args...>`

<a id="gate-f479a99c84e1b811"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@e8ecfad7 第 1727 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1727)

<a id="gate-64db0880bd606ca5"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [hpc-ops@383b07ad 第 1723 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1723)

<a id="gate-00e967bfb45d6dcf"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@147f5673 第 1446 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1446)

<a id="gate-94fd1be326d0ec17"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@71275920 第 1446 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1446)

<a id="gate-522bf27fb335e558"></a> `a_type 的字节数` 必须等于 `4`。 [cutlass@e8ecfad7 第 1722 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1722)

<a id="gate-e2a783482198f8d3"></a> `a_type 的字节数` 必须等于 `4`。 [hpc-ops@383b07ad 第 1718 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1718)

<a id="gate-995a48be9afd64ba"></a> `a_type 的字节数` 必须等于 `4`。 [cutlass@147f5673 第 1441 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1441)

<a id="gate-3dd8aaf92ed7f860"></a> `a_type 的字节数` 必须等于 `4`。 [cutlass@71275920 第 1441 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1441)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-647ee10bccb6c9e7"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@e8ecfad7 第 1168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1168)

<a id="gate-363b0779922aa5e0"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [hpc-ops@383b07ad 第 1164 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1164)

<a id="gate-d79a72b41e0c41f1"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@147f5673 第 1164 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1164)

<a id="gate-6dc04642b0bbfaa3"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@71275920 第 1164 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1164)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-3022bb1a6391cf7f"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1206)

<a id="gate-42d28cc234acc75f"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1202 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1202)

<a id="gate-a1db16e7691ac59e"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 1202 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1202)

<a id="gate-ce20535575b29b3c"></a> `TB` 必须满足寄存器存储条件。 [cutlass@71275920 第 1202 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1202)

<a id="gate-e505c4000c3fb6b7"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1205)

<a id="gate-2e82f669375b2354"></a> `TA` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1201 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1201)

<a id="gate-29a9d97133b2feb7"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1201 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1201)

<a id="gate-ce8d560c8e564601"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1201 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1201)

<a id="gate-bb86d673332fffb8"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1207 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1207)

<a id="gate-144b10d4335545d8"></a> `TC` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1203 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1203)

<a id="gate-166b7e2f3890f5e7"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1203 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1203)

<a id="gate-ef12cef7561a17df"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1203 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1203)

<a id="gate-544a15990f76aeb6"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1204 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1204)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
