# SM100 mma · 编译时的形状与类型条件（2）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm100_umma · `SM100_MMA_F16BF16_TS`

<a id="gate-09429369bd06fc0b"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 178 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L178)

## mma_sm100_umma · `SM100_MMA_F16BF16_TS_SCALED`

<a id="gate-cf9a7a97724ae929"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 389 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L389)

<a id="gate-c8c4b76c26c6ba84"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 389 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L389)

<a id="gate-c2994f47817670ac"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@147f5673 第 259 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L259)

<a id="gate-a350b5edec82758f"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@71275920 第 259 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L259)

<a id="gate-5d7adcab4a30226a"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 388 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L388)

<a id="gate-59f81b2c31cfc56e"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 388 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L388)

<a id="gate-41c9985944f12eca"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 258 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L258)

<a id="gate-720f48e71546acc3"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 258 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L258)

<a id="gate-443b9b3f12707782"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 393 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L393)

<a id="gate-e61cf2461ed65ff3"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 393 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L393)

<a id="gate-0151ac5e7e22af51"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 263 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L263)

<a id="gate-f82f234b0b9375d1"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 263 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L263)

## mma_sm100_umma · `SM100_MMA_F8F6F4_2x1SM_SS_SPARSE`

<a id="gate-5638d8c112397b8d"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1584 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1584)

<a id="gate-d1b26e8068ec3241"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1576 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1576)

<a id="gate-5742fba72f9b3b38"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1320 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1320)

<a id="gate-fa4b1abea65ed292"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1320 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1320)

<a id="gate-57e58cbbed42294c"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 1583 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1583)

<a id="gate-a9e5181d7215c200"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 1575 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1575)

<a id="gate-6e64e74842fba2e8"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 1319 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1319)

<a id="gate-1ff26f6f4391bb26"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 1319 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1319)

## mma_sm100_umma · `SM100_MMA_F8F6F4_2x1SM_TS`

<a id="gate-80ef2e3e99a0bd78"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1339 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1339)

<a id="gate-a4eba540e9c87f2f"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1335 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1335)

<a id="gate-155f3602dc98aca9"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1079 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1079)

<a id="gate-75eabbee01521b80"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1079 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1079)

<a id="gate-bebdb145ddb78ea9"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 1338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1338)

<a id="gate-5a491162369ba8b3"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 1334 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1334)

<a id="gate-6f5b439012183735"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 1078 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1078)

<a id="gate-17d8c8dd55108a1b"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 1078 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1078)

<a id="gate-84e4655c62010cc1"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 1340 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1340)

<a id="gate-e5654ce34894c5ce"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 1336 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1336)

<a id="gate-0a1e02c1d1b8c7af"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 1080 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1080)

<a id="gate-a2ec9e5473a3cbeb"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 1080 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1080)

## mma_sm100_umma · `SM100_MMA_F8F6F4_SS_SPARSE`

<a id="gate-21f51ab793a085b8"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 1380 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1380)

<a id="gate-b0b3e7d182aa6c19"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 1376 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1376)

<a id="gate-c93298a7c408eed7"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@147f5673 第 1120 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1120)

<a id="gate-7feaa3460c22aaca"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@71275920 第 1120 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1120)

<a id="gate-8bbeb221f4623d5c"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 1379 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1379)

<a id="gate-c417d733bfe56ca3"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 1375 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1375)

<a id="gate-f2d52b5b8dfdee66"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 1119 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1119)

<a id="gate-3d2e4bc602468e3b"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 1119 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1119)

## mma_sm100_umma · `SM100_MMA_F8F6F4_TS`

<a id="gate-e4047c830793378f"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 1295 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1295)

<a id="gate-104bb92928fe14de"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 1291 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1291)

<a id="gate-1b5d7d5777afbe71"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@147f5673 第 1035 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1035)

<a id="gate-84a8a7606b4473f2"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@71275920 第 1035 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1035)

<a id="gate-f60f8f8bfc007702"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 1294 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1294)

<a id="gate-5d11cf0399d99002"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 1290 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1290)

<a id="gate-2e911ca2f66cbd3c"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 1034 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1034)

<a id="gate-11d5957e9d724fba"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 1034 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1034)

<a id="gate-d939e456c848193c"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 1299 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1299)

<a id="gate-5108ca2d91061882"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 1295 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1295)

<a id="gate-b6872eeb13289462"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 1039 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1039)

<a id="gate-0c5dab60103cbddb"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 1039 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1039)

## mma_sm100_umma · `SM100_MMA_MXF4NVF4_2x1SM_SS_SPARSE`

<a id="gate-332015cccea24068"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1836 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1836)

<a id="gate-e9cb58202645b870"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1828 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1828)

<a id="gate-a15607d3b842b234"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1572 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1572)

<a id="gate-235270c940d8c543"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1572 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1572)

<a id="gate-053077ebaec159a7"></a> 以下任选一项：（`VS` 必须等于 `32`）；（`VS` 必须等于 `64`）。 [cutlass@e8ecfad7 第 1837 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1837)

<a id="gate-3de5bcd06942175a"></a> 以下任选一项：（`VS` 必须等于 `32`）；（`VS` 必须等于 `64`）。 [hpc-ops@383b07ad 第 1829 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1829)

<a id="gate-c3ffd857cfeced21"></a> 以下任选一项：（`VS` 必须等于 `32`）；（`VS` 必须等于 `64`）。 [cutlass@147f5673 第 1573 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1573)

<a id="gate-d0a53b5666a54573"></a> 以下任选一项：（`VS` 必须等于 `32`）；（`VS` 必须等于 `64`）。 [cutlass@71275920 第 1573 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1573)

## mma_sm100_umma · `SM100_MMA_MXF4NVF4_SS_SPARSE`

<a id="gate-0330617f2cee5c59"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1696 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1696)

<a id="gate-0a868d8b01bca91b"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1688 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1688)

<a id="gate-d3a037e6b75d316c"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1432 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1432)

<a id="gate-eaf9c3f33535881f"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1432 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1432)

<a id="gate-dd1042afd7cf2b7e"></a> `M` 必须等于 `128`。 [cutlass@e8ecfad7 第 1695 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1695)

<a id="gate-91bf165d17f3919f"></a> `M` 必须等于 `128`。 [hpc-ops@383b07ad 第 1687 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1687)

<a id="gate-e3eea66784a84964"></a> `M` 必须等于 `128`。 [cutlass@147f5673 第 1431 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1431)

<a id="gate-f35536058d322528"></a> `M` 必须等于 `128`。 [cutlass@71275920 第 1431 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1431)

## mma_sm100_umma · `SM100_MMA_MXF4_2x1SM_SS`

<a id="gate-e42450cd3431b242"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1767 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1767)

<a id="gate-6b93e1c41da2ef4e"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1759 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1759)

<a id="gate-4cdff00d4c5f492d"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1503 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1503)

<a id="gate-15d761c34f94be55"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1503 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1503)

<a id="gate-2a092e021269cf48"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@e8ecfad7 第 1768 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1768)

<a id="gate-3203a21c736c574c"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [hpc-ops@383b07ad 第 1760 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1760)

<a id="gate-3d2f34e387f7e9f3"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@147f5673 第 1504 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1504)

<a id="gate-d7dd36829a57f545"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@71275920 第 1504 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1504)

<a id="gate-3f9a439544ef06d7"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 1766 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1766)

<a id="gate-49db865e2257fff2"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 1758 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1758)

<a id="gate-c5555329e8212ef9"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 1502 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1502)

<a id="gate-f65749a2c9187e56"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 1502 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1502)

## mma_sm100_umma · `SM100_MMA_MXF4_SS`

<a id="gate-f0c19f2fcafe691f"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1625 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1625)

<a id="gate-28f86b7130ed7f3a"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1617 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1617)

<a id="gate-963f016e06699336"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1361 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1361)

<a id="gate-e4963fadb5ce8480"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1361 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1361)

<a id="gate-6d051e04e778796e"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@e8ecfad7 第 1626 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1626)

<a id="gate-46a1fea50e5445d6"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [hpc-ops@383b07ad 第 1618 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1618)

<a id="gate-626f717c357bebba"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@147f5673 第 1362 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1362)

<a id="gate-1662b25fced3c3f6"></a> 以下任选一项：（`VS` 必须等于 `16`）；（`VS` 必须等于 `32`）。 [cutlass@71275920 第 1362 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1362)

<a id="gate-b65b1d740d691b3b"></a> `M` 必须等于 `128`。 [cutlass@e8ecfad7 第 1624 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1624)

<a id="gate-04fb21ed022891bb"></a> `M` 必须等于 `128`。 [hpc-ops@383b07ad 第 1616 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1616)

<a id="gate-706beb9c6eddd3b4"></a> `M` 必须等于 `128`。 [cutlass@147f5673 第 1360 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1360)

<a id="gate-980392d45139ffe0"></a> `M` 必须等于 `128`。 [cutlass@71275920 第 1360 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1360)

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_2x1SM_SS`

<a id="gate-c486dac100e199d4"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1544 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1544)

<a id="gate-261e56c5d64a934e"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1536 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1536)

<a id="gate-1000734dc50d69b9"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1280 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1280)

<a id="gate-6bd050a08e040ab8"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1280 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1280)

<a id="gate-1461abdf8afbe3fd"></a> `M` 必须等于 `256`。 [cutlass@e8ecfad7 第 1543 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1543)

<a id="gate-3ad187e73efd32ed"></a> `M` 必须等于 `256`。 [hpc-ops@383b07ad 第 1535 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1535)

<a id="gate-393cab047ef2f97b"></a> `M` 必须等于 `256`。 [cutlass@147f5673 第 1279 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1279)

<a id="gate-35dd2ebeb132664d"></a> `M` 必须等于 `256`。 [cutlass@71275920 第 1279 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1279)

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_2x1SM_SS_SPARSE`

<a id="gate-b0b137dec702dbe5"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1503 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1503)

<a id="gate-afb06cb9812d0960"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1495 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1495)

<a id="gate-223a54e9bb5c5940"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1239 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1239)

<a id="gate-23ecaf0ddb06afb3"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1239 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1239)

<a id="gate-3b47c2afed0704c8"></a> `M` 必须等于 `256`。 [cutlass@e8ecfad7 第 1502 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1502)

<a id="gate-43902027bcb62827"></a> `M` 必须等于 `256`。 [hpc-ops@383b07ad 第 1494 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1494)

<a id="gate-0abbda8324310ded"></a> `M` 必须等于 `256`。 [cutlass@147f5673 第 1238 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1238)

<a id="gate-7d12723dda771c1e"></a> `M` 必须等于 `256`。 [cutlass@71275920 第 1238 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1238)

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_SS`

<a id="gate-116ea1b158b3d4ad"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1253 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1253)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
