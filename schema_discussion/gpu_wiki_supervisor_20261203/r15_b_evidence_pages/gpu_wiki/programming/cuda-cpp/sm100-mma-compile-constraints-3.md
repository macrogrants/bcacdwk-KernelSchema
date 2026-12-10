# SM100 mma · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_SS`

<a id="gate-aee4ce646906c805"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1249 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1249)

<a id="gate-ad11f54056549f46"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 993 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L993)

<a id="gate-0600f5c4676ca444"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 993 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L993)

<a id="gate-f9a38b6744225565"></a> `M` 必须等于 `128`。 [cutlass@e8ecfad7 第 1252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1252)

<a id="gate-6e84dfe796edfc8d"></a> `M` 必须等于 `128`。 [hpc-ops@383b07ad 第 1248 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1248)

<a id="gate-b40b9368be69e17b"></a> `M` 必须等于 `128`。 [cutlass@147f5673 第 992 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L992)

<a id="gate-5aff46ad53c1c673"></a> `M` 必须等于 `128`。 [cutlass@71275920 第 992 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L992)

## mma_sm100_umma · `SM100_MMA_MXF8F6F4_SS_SPARSE`

<a id="gate-246ca14c9f5aa5ad"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1423 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1423)

<a id="gate-35e40c3bce804134"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1419 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1419)

<a id="gate-3a7d7d83abb14900"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 1163 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1163)

<a id="gate-7afccecb1fbcb129"></a> 同时满足：（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 1163 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1163)

<a id="gate-02325c0b31eab549"></a> `M` 必须等于 `128`。 [cutlass@e8ecfad7 第 1422 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1422)

<a id="gate-db85bb4bc744335f"></a> `M` 必须等于 `128`。 [hpc-ops@383b07ad 第 1418 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1418)

<a id="gate-120cc2751151bc7c"></a> `M` 必须等于 `128`。 [cutlass@147f5673 第 1162 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L1162)

<a id="gate-95ef5aa1cc9b1dda"></a> `M` 必须等于 `128`。 [cutlass@71275920 第 1162 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L1162)

## mma_sm100_umma · `SM100_MMA_S8_2x1SM_SS`

<a id="gate-84eab90f532f1603"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1093 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1093)

<a id="gate-8ab233dd3cc930d8"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1093 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1093)

<a id="gate-34b81c5314adfae7"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 837 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L837)

<a id="gate-ed516eb74b3e1662"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 837 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L837)

<a id="gate-eb226a578b5b3783"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 1092 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1092)

<a id="gate-42e1960f9714b032"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 1092 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1092)

<a id="gate-e93d991a4d46aba8"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 836 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L836)

<a id="gate-8d53587780a9b946"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 836 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L836)

## mma_sm100_umma · `SM100_MMA_S8_2x1SM_SS_SPARSE`

<a id="gate-b740cb0a828a26e7"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1175 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1175)

<a id="gate-b1a207f30b8221ac"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1175 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1175)

<a id="gate-3303e442ed648973"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 919 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L919)

<a id="gate-6a8466d02839dbe3"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 919 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L919)

<a id="gate-fe2146cf7322dbf8"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 1174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1174)

<a id="gate-25091dd828518724"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 1174 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1174)

<a id="gate-43d75d0c6dd9e387"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 918 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L918)

<a id="gate-6410b3abd7ef93ca"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 918 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L918)

## mma_sm100_umma · `SM100_MMA_S8_2x1SM_TS`

<a id="gate-17c044ec61bc297a"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 1134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1134)

<a id="gate-ea79179a44762772"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 1134 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1134)

<a id="gate-eb0053116fd8255b"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 878 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L878)

<a id="gate-713e245c8daa6fce"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 878 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L878)

<a id="gate-70be8158edeac878"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 1133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1133)

<a id="gate-e7f0551073f24177"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 1133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1133)

<a id="gate-b33790bde3e83eb5"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 877 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L877)

<a id="gate-6902143b4914653c"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 877 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L877)

<a id="gate-933a186b8c80b949"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 1135 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1135)

<a id="gate-638928dce0fea835"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 1135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1135)

<a id="gate-25bc367e913176b3"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 879 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L879)

<a id="gate-5798ec9faad00ee9"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 879 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L879)

## mma_sm100_umma · `SM100_MMA_S8_SS`

<a id="gate-9148fb057d57656c"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 971 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L971)

<a id="gate-b7b749954194946d"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 971 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L971)

<a id="gate-dba41e520a9dbfab"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 715 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L715)

<a id="gate-32fe7b8ecd4d42b5"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 715 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L715)

<a id="gate-b9295d408055ad89"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 972 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L972)

<a id="gate-58f348880b313bad"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 972 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L972)

<a id="gate-26e0467ff1aa21de"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@147f5673 第 716 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L716)

<a id="gate-0cd40b85434cb88e"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@71275920 第 716 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L716)

<a id="gate-c220893c69364602"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 970 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L970)

<a id="gate-b1b73a81d61997ef"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 970 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L970)

<a id="gate-9522b4fc0e335dc9"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@147f5673 第 714 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L714)

<a id="gate-5aaf06099c0fb9cb"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@71275920 第 714 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L714)

## mma_sm100_umma · `SM100_MMA_S8_SS_SPARSE`

<a id="gate-d3e2bb8aa19b409c"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 1052 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1052)

<a id="gate-9ded74865834673c"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 1052 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1052)

<a id="gate-181b0ca2e7db5946"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 796 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L796)

<a id="gate-bf7901c89ba85370"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 796 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L796)

<a id="gate-d99903407cee2726"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 1053 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1053)

<a id="gate-1e24ab643e426895"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 1053 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1053)

<a id="gate-ad03f69483af63f9"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@147f5673 第 797 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L797)

<a id="gate-4115e177cbab0e31"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@71275920 第 797 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L797)

<a id="gate-f7958fa0294d6125"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 1051 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1051)

<a id="gate-41a5d2e3738a9b41"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 1051 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1051)

<a id="gate-61a6a1f09aed931f"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@147f5673 第 795 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L795)

<a id="gate-28986994d38119d9"></a> `c_type`、`int32_t` 必须满足“类型相同”。 [cutlass@71275920 第 795 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L795)

## mma_sm100_umma · `SM100_MMA_S8_TS`

<a id="gate-7f1a12dd2734817c"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@e8ecfad7 第 1011 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1011)

<a id="gate-649e3ca099bb6120"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [hpc-ops@383b07ad 第 1011 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1011)

<a id="gate-29e591d15d1c46a1"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@147f5673 第 755 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L755)

<a id="gate-a9ee69796be263d0"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cutlass@71275920 第 755 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L755)

<a id="gate-7ba8ce37579ce87d"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@e8ecfad7 第 1012 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1012)

<a id="gate-5ae5538213c79b22"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [hpc-ops@383b07ad 第 1012 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1012)

<a id="gate-a0c21cf27636ee25"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@147f5673 第 756 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L756)

<a id="gate-7a95fda003e5bac2"></a> 以下任选一项：（`N` 必须等于 `8`）；（同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cutlass@71275920 第 756 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L756)

<a id="gate-71cef713743edbea"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 1013 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1013)

<a id="gate-5281e41396808412"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 1013 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L1013)

<a id="gate-d38dec6b2bbcc0c7"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 757 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L757)

<a id="gate-3c834d40f7f7ca49"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@71275920 第 757 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L757)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_SS`

<a id="gate-21c1162179c59eb7"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 515 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L515)

<a id="gate-06642734b48d44d1"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 515 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L515)

<a id="gate-7994fe17e1346edb"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 385 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L385)

<a id="gate-6a7541ceefa20b46"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 385 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L385)

<a id="gate-480cce861d53f5c8"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 514 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L514)

<a id="gate-8444c474485145ae"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 514 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L514)

<a id="gate-0fbbbd2555461f62"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 384 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L384)

<a id="gate-47312532a41709e4"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 384 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L384)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_SS_SCALED`

<a id="gate-2ab385e2c981009a"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 721 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L721)

<a id="gate-e349d55945c1c2b8"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 721 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L721)

<a id="gate-30f5a9e15b55256c"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 720 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L720)

<a id="gate-a9eb78db31b8c92f"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 720 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L720)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_SS_SPARSE`

<a id="gate-01c920fb8694628e"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 889 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L889)

<a id="gate-99c65fa66d26d31a"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 889 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L889)

<a id="gate-b001f215402c0caf"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 633 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L633)

<a id="gate-1f04c1730c036f40"></a> 同时满足：（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 633 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L633)

<a id="gate-9cc0773418dbddda"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 888 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L888)

<a id="gate-ffd4d830279a4da6"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 888 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L888)

<a id="gate-646a29a80ea2c19e"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 632 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L632)

<a id="gate-fcc0199365843432"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 632 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L632)

## mma_sm100_umma · `SM100_MMA_TF32_2x1SM_TS`

<a id="gate-654d548b8f31e495"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@e8ecfad7 第 596 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L596)

<a id="gate-7586dd322b080e20"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [hpc-ops@383b07ad 第 596 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L596)

<a id="gate-f67c7a1447cd4eba"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@147f5673 第 466 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L466)

<a id="gate-ac64e8b4a4ccc17d"></a> 同时满足：（`N` 可被 `32` 整除）；（`32` 最大为 `N`）；（`N` 最大为 `256`）。 [cutlass@71275920 第 466 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L466)

<a id="gate-1e58abe1475fd281"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@e8ecfad7 第 595 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L595)

<a id="gate-58255a8ab2a4ce20"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [hpc-ops@383b07ad 第 595 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L595)

<a id="gate-7342be675101cdfa"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@147f5673 第 465 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L465)

<a id="gate-3b03eea226916ea0"></a> 以下任选一项：（`M` 必须等于 `128`）；（`M` 必须等于 `256`）。 [cutlass@71275920 第 465 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/mma_sm100_umma.hpp#L465)

<a id="gate-fe2c620482a00e01"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 597 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L597)

<a id="gate-a9485dcffdc49525"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 597 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/mma_sm100_umma.hpp#L597)

<a id="gate-01b1a9415a01b515"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@147f5673 第 467 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/arch/mma_sm100_umma.hpp#L467)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
