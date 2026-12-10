# SM100 mma · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_TS`

<a id="gate-a10706c32d80577f"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 467 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L467)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_TS_INTERLEAVED_CF32CTF32CTF32CF32_TN`

<a id="gate-495781068db076eb"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 679 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L679)

<a id="gate-9c6078964cd516bb"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 679 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L679)

<a id="gate-6c8280a66396f299"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 678 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L678)

<a id="gate-f44cf58c07e305f2"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 678 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L678)

<a id="gate-2641efc8451e7559"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 680 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L680)

<a id="gate-7a94f6cf7a98a08c"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 680 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L680)

<a id="gate-58d9d3a4bc2fb995"></a> `b_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 681 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L681)

<a id="gate-192a2d41acbaac37"></a> `b_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 681 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L681)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_TS_SCALED`

<a id="gate-112e97a92f137f9e"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 804 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L804)

<a id="gate-aa7f4949cec3784c"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 804 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L804)

<a id="gate-98ee52c0b44c5747"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 803 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L803)

<a id="gate-80764e881de4bc71"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 803 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L803)

<a id="gate-a714348a2426ec71"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 805 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L805)

<a id="gate-26ed5447632ee254"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 805 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L805)

## mma_sm100_umma · `SM100_MMA_TF32_SS`

<a id="gate-3a6b8d64689385d3"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 49 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L49)

<a id="gate-80e1ff4170ce4f30"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 49 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L49)

<a id="gate-3b510bfcb2c137ff"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 49 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L49)

<a id="gate-8ea6a4a1be6c48bc"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 49 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L49)

<a id="gate-4963b9feedb8465a"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 48 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L48)

<a id="gate-b09712d7b69b3cbb"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 48 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L48)

<a id="gate-878a57b6c9e3a327"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 48 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L48)

<a id="gate-bb59b23a542ff347"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 48 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L48)

## mma_sm100_umma · `SM100_MMA_TF32_SS_SCALED`

<a id="gate-474f84e8a3cf7273"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 261 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L261)

<a id="gate-ead294ece0ebe7f1"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 261 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L261)

<a id="gate-b846240cc33e466c"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 260 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L260)

<a id="gate-c9cbbde672cf8575"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 260 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L260)

## mma_sm100_umma · `SM100_MMA_TF32_SS_SPARSE`

<a id="gate-aae9721bd815e3f3"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 433 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L433)

<a id="gate-c458530eec14bd9b"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 433 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L433)

<a id="gate-ea314f4b96b92c0c"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 303 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L303)

<a id="gate-b62dc9cd6196de3d"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 303 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L303)

<a id="gate-b6accfce1663c181"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 432 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L432)

<a id="gate-0cf95bfa57d0a41a"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 432 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L432)

<a id="gate-fd717ddd2eee182f"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 302 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L302)

<a id="gate-4019cb0124b59c97"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 302 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L302)

## mma_sm100_umma · `SM100_MMA_TF32_TS`

<a id="gate-3f9fa8d858b0f140"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L130)

<a id="gate-10773d8a186331a2"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L130)

<a id="gate-cb01c8f0e18a773e"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@147f5673 第 130 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L130)

<a id="gate-d4b06fe142aeab14"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@71275920 第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L130)

<a id="gate-9889e2939f0c5d86"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L129)

<a id="gate-024757fd899f31c5"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L129)

<a id="gate-999d1b25d256b961"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 129 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L129)

<a id="gate-f9c2c072c92a849f"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 129 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L129)

<a id="gate-3e895fd40481e93d"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L134)

<a id="gate-3c94ef0f38a0c0a3"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 134 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L134)

<a id="gate-91e7e762761d10d7"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 134 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L134)

<a id="gate-2c3a16ed7c419b38"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 134 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L134)

## mma_sm100_umma · `SM100_MMA_TF32_TS_INTERLEAVED_CF32CTF32CTF32CF32_TN`

<a id="gate-03ed1c21921dfe59"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L217)

<a id="gate-503afc490b7471cc"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 217 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L217)

<a id="gate-57bcf86747100aa6"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L216)

<a id="gate-429a6d4c20f9a90e"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 216 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L216)

<a id="gate-37fe74a0f68293ee"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L221)

<a id="gate-5514b815dffcf0d9"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 221 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L221)

<a id="gate-7993a7f91d67eda6"></a> `b_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L222)

<a id="gate-b4a649650f66a71f"></a> `b_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 222 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L222)

## mma_sm100_umma · `SM100_MMA_TF32_TS_SCALED`

<a id="gate-1db920e3baa7df11"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 344 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L344)

<a id="gate-d9d0f8af869da937"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 344 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L344)

<a id="gate-34960ee9ecbe1aed"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 343 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L343)

<a id="gate-24879fd11fe6ab45"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 343 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L343)

<a id="gate-760a541341674003"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 348 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L348)

<a id="gate-140e80d39504fdec"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 348 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L348)

## mma_sm100_umma · `SM103_MXF4_ULTRA_2x1SM_SS_VS`

<a id="gate-29e146eee1eda318"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [cutlass@e8ecfad7 第 1979 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1979)

<a id="gate-3acda437550f3eef"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [hpc-ops@383b07ad 第 1971 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1971)

<a id="gate-d9c4c5ed85c6ec24"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [cutlass@147f5673 第 1715 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1715)

<a id="gate-5227b427ebe3b1a9"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [cutlass@71275920 第 1715 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1715)

<a id="gate-24bf038e06100a3e"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1978 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1978)

<a id="gate-b8a8a13da033ceb0"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1970 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1970)

<a id="gate-06290aec9e571734"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1714 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1714)

<a id="gate-bc3fa242f870c196"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1714 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1714)

<a id="gate-b63d3b1472a5185a"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 1977 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1977)

<a id="gate-e8f3e5b7115e104e"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 1969 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1969)

<a id="gate-1975286be9c17148"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 1713 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1713)

<a id="gate-e46214dceb0893ff"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 1713 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1713)

## mma_sm100_umma · `SM103_MXF4_ULTRA_SS_VS`

<a id="gate-dfaf06db598ec560"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [cutlass@e8ecfad7 第 1910 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1910)

<a id="gate-e4fa1d01b250d146"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [hpc-ops@383b07ad 第 1902 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1902)

<a id="gate-1487879d3245952d"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [cutlass@147f5673 第 1646 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1646)

<a id="gate-157e2f1f39091554"></a> 以下任选一项：（`(VS` 必须等于 `32) & (is_same_v<a_type, cutlass::float_e2m1_t> && is_same_v<sf_type, cutlass::float_ue8m0_t>)`）；（`VS` 必须等于 `16`）。 [cutlass@71275920 第 1646 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1646)

<a id="gate-12d70511ba42984f"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1909 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1909)

<a id="gate-a6e0f590ba7e2a8e"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1901 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1901)

<a id="gate-9b4aca6f8cd860b4"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1645 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1645)

<a id="gate-f1f8089be6b8cf4e"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1645 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1645)

<a id="gate-881d1a2bafe9debf"></a> `M` 必须等于 `128`。 [cutlass@e8ecfad7 第 1908 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1908)

<a id="gate-34d66929da84b83c"></a> `M` 必须等于 `128`。 [hpc-ops@383b07ad 第 1900 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1900)

<a id="gate-0dfee888568557f0"></a> `M` 必须等于 `128`。 [cutlass@147f5673 第 1644 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1644)

<a id="gate-52df4736e254646f"></a> `M` 必须等于 `128`。 [cutlass@71275920 第 1644 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1644)

## mma_traits_sm100 · `::SmemDescriptor make_umma_desc`

<a id="gate-fd55c00cab9b7098"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`LAYOUT_TYPE` 必须不同于 `UMMA::LayoutType::SWIZZLE_128B_BASE32B`。 [cutlass@e8ecfad7 第 282 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L282)

<a id="gate-b7abd81b0447949b"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`LAYOUT_TYPE` 必须不同于 `UMMA::LayoutType::SWIZZLE_128B_BASE32B`。 [hpc-ops@383b07ad 第 282 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L282)

<a id="gate-60fdab812492a3d2"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`LAYOUT_TYPE` 必须不同于 `UMMA::LayoutType::SWIZZLE_128B_BASE32B`。 [cutlass@147f5673 第 282 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L282)

<a id="gate-cca390a1c2bd6b01"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`LAYOUT_TYPE` 必须不同于 `UMMA::LayoutType::SWIZZLE_128B_BASE32B`。 [cutlass@71275920 第 282 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L282)

<a id="gate-d5b24cc7c506e553"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `UMMA::Major::MN`）；（`MajorMode` 必须不同于 `UMMA::Major::K`）。 [cutlass@e8ecfad7 第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L305)

<a id="gate-70c7feaf872104ea"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `UMMA::Major::MN`）；（`MajorMode` 必须不同于 `UMMA::Major::K`）。 [hpc-ops@383b07ad 第 305 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L305)

<a id="gate-2372ae70cda83cf0"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `UMMA::Major::MN`）；（`MajorMode` 必须不同于 `UMMA::Major::K`）。 [cutlass@147f5673 第 305 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L305)

<a id="gate-c375d5cde4ccc904"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)，前项的 else 分支` 生效时，同时满足：（`MajorMode` 必须不同于 `UMMA::Major::MN`）；（`MajorMode` 必须不同于 `UMMA::Major::K`）。 [cutlass@71275920 第 305 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L305)

<a id="gate-abfc97b32894a4db"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@e8ecfad7 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L210)

<a id="gate-3ce05586f36268ec"></a> `TLayout::rank` 必须等于 `2`。 [hpc-ops@383b07ad 第 210 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L210)

<a id="gate-047c03936493681a"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@147f5673 第 210 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L210)

<a id="gate-13d9068f2e05dd49"></a> `TLayout::rank` 必须等于 `2`。 [cutlass@71275920 第 210 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L210)

<a id="gate-c98189a9fd242b07"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@e8ecfad7 第 255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L255)

<a id="gate-65299f5efd75ee73"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@e8ecfad7 第 290 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L290)

<a id="gate-9a7e8ef9103e145a"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [hpc-ops@383b07ad 第 255 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L255)

<a id="gate-41bbc60f4f21a9fb"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [hpc-ops@383b07ad 第 290 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L290)

<a id="gate-b4f1ef1b1a27cb07"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@147f5673 第 255 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L255)

<a id="gate-7d8c1912fdc8a86c"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@147f5673 第 290 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L290)

<a id="gate-4dd02b8a49085807"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@71275920 第 255 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L255)

<a id="gate-8ed790f0fa413af8"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，两个 mode 的嵌套结构必须相容，传入 `canonical_layout, Shape<Shape<_1,_1>,Shape<_1,_1>>{}`。 [cutlass@71275920 第 290 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L290)

<a id="gate-42590f29b8255618"></a> `TEngine` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L209)

<a id="gate-81b7ee084a89b5b5"></a> `TEngine` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 209 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L209)

<a id="gate-6a0ac82afdc8c68f"></a> `TEngine` 必须满足共享内存条件。 [cutlass@147f5673 第 209 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L209)

<a id="gate-8716611f5e0ee64d"></a> `TEngine` 必须满足共享内存条件。 [cutlass@71275920 第 209 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L209)

<a id="gate-378cc0820e4fdd09"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 283 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L283)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
