# SM100 mma · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `::SmemDescriptor make_umma_desc`

<a id="gate-458293f6c03b1fb4"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [hpc-ops@383b07ad 第 283 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L283)

<a id="gate-119fba34b5145db8"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@147f5673 第 283 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L283)

<a id="gate-1202444d04c841dd"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`u128_tensor 的 mode 0 长度 % Int<8>{}` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 283 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L283)

<a id="gate-361b5d20683a3aad"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@e8ecfad7 第 259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L259)

<a id="gate-6784394c0c11acdb"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@e8ecfad7 第 294 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L294)

<a id="gate-d4e4ff92291c8856"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [hpc-ops@383b07ad 第 259 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L259)

<a id="gate-1d90c8556f8fd1b8"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [hpc-ops@383b07ad 第 294 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L294)

<a id="gate-a2b511033c340ecc"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@147f5673 第 259 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L259)

<a id="gate-4655cd8630c7cad3"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@147f5673 第 294 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L294)

<a id="gate-45f821bbc5d49f1e"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@71275920 第 259 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L259)

<a id="gate-b206f8e9831e7a1c"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_00` 必须等于 `expected_stride_00`。 [cutlass@71275920 第 294 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L294)

<a id="gate-1c69150c5bc59759"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@e8ecfad7 第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L262)

<a id="gate-03fb0b50770e9ce3"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@e8ecfad7 第 297 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L297)

<a id="gate-cab6eed6a70bc5e8"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [hpc-ops@383b07ad 第 262 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L262)

<a id="gate-0ef4ed9695a9eb2e"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [hpc-ops@383b07ad 第 297 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L297)

<a id="gate-eaa1632313fb0448"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@147f5673 第 262 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L262)

<a id="gate-0b46eafec6e5b361"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@147f5673 第 297 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L297)

<a id="gate-2e6897c2c05e0508"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@71275920 第 262 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L262)

<a id="gate-3f5fd286b549ac2a"></a> 当 `条件分支 (MajorMode == UMMA::Major::MN)，前项的 else 分支，条件分支 (MajorMode == UMMA::Major::K)` 生效时，`stride_10` 必须等于 `expected_stride_10`。 [cutlass@71275920 第 297 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L297)

## mma_traits_sm100 · `::get_utccp_smem_desc_tensor`

<a id="gate-a3a2c1998913e5cd"></a> 同时满足：（`VecLayout::rank` 必须等于 `2`）；（`shape<1>(VecLayout{})` 必须等于 `1`）。 [cutlass@e8ecfad7 第 406 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L406)

<a id="gate-f379acec37cca56a"></a> 同时满足：（`VecLayout::rank` 必须等于 `2`）；（`shape<1>(VecLayout{})` 必须等于 `1`）。 [hpc-ops@383b07ad 第 402 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L402)

<a id="gate-9672287f8a37cdd8"></a> 同时满足：（`VecLayout::rank` 必须等于 `2`）；（`shape<1>(VecLayout{})` 必须等于 `1`）。 [cutlass@147f5673 第 402 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L402)

<a id="gate-a1a6316630846987"></a> 同时满足：（`VecLayout::rank` 必须等于 `2`）；（`shape<1>(VecLayout{})` 必须等于 `1`）。 [cutlass@71275920 第 402 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L402)

<a id="gate-20fe4b79f2304e02"></a> `TEngine` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 407 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L407)

<a id="gate-7f7eff2186da44cf"></a> `TEngine` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 403 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L403)

<a id="gate-acf1fdbb26e8a219"></a> `TEngine` 必须满足共享内存条件。 [cutlass@147f5673 第 403 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L403)

<a id="gate-97f0fa6dc7e5f1eb"></a> `TEngine` 必须满足共享内存条件。 [cutlass@71275920 第 403 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L403)

<a id="gate-a0b942f0a7207c06"></a> `VecLayout` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L408)

<a id="gate-200d7ab061f04144"></a> `VecLayout` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 404 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L404)

<a id="gate-5ac2558f9b3e78a9"></a> `VecLayout` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 404 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L404)

<a id="gate-44bfde2cc230075d"></a> `VecLayout` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 404 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L404)

## mma_traits_sm100 · `::layout_type`

<a id="gate-e4c91b713332d92a"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L144)

<a id="gate-c5f82cb790ad0f3f"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [hpc-ops@383b07ad 第 144 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L144)

<a id="gate-cd8206b2db2332c1"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@147f5673 第 144 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L144)

<a id="gate-874835ead916ff88"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@71275920 第 144 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L144)

<a id="gate-f7b0bef9dde8d2db"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@e8ecfad7 第 152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L152)

<a id="gate-1e5dfe65d10cdcde"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [hpc-ops@383b07ad 第 152 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L152)

<a id="gate-2db6ec32e48de54b"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@147f5673 第 152 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L152)

<a id="gate-22c1319721972f95"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@71275920 第 152 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L152)

<a id="gate-b21f6c91ea8b5f57"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支` 生效时，`M` 必须等于 `5`。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L156)

<a id="gate-536db44a7d3abe5a"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支` 生效时，`M` 必须等于 `5`。 [hpc-ops@383b07ad 第 156 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L156)

<a id="gate-b22f9d88b414f6c0"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支` 生效时，`M` 必须等于 `5`。 [cutlass@147f5673 第 156 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L156)

<a id="gate-aaf42f1551100c07"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支` 生效时，`M` 必须等于 `5`。 [cutlass@71275920 第 156 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L156)

<a id="gate-b72e7b3cf1a4d451"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@e8ecfad7 第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L153)

<a id="gate-17f59c32e8f8fbb9"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [hpc-ops@383b07ad 第 153 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L153)

<a id="gate-2d1fc332e4485c97"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@147f5673 第 153 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L153)

<a id="gate-6bf7f8558188ae08"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@71275920 第 153 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L153)

<a id="gate-cb22492b398cacc5"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L142)

<a id="gate-5c4293f36607686d"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [hpc-ops@383b07ad 第 142 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L142)

<a id="gate-5a90b189a5964e81"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@147f5673 第 142 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L142)

<a id="gate-f6e0c957deeeaec5"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@71275920 第 142 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L142)

<a id="gate-3f4364dd4741d3e5"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 133 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L133)

<a id="gate-225c7d0b4dac058b"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 133 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L133)

<a id="gate-274ca7bc82fbd1a4"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@147f5673 第 133 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L133)

<a id="gate-dbfadb8e0bd023a2"></a> `uint128_t`、`typename Engine::value_type` 必须满足“类型相同”。 [cutlass@71275920 第 133 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L133)

## mma_traits_sm100 · `::mma_unpack`

<a id="gate-1dc3d51e89f0ec34"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1425 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1425)

<a id="gate-b781cbe3fdf45635"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2363 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2363)

<a id="gate-c93c1f119f051658"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3564 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3564)

<a id="gate-647ce625c2df9f39"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4136)

<a id="gate-da52a0940e202e8b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4329 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4329)

<a id="gate-1a9fc8ca1eee7944"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4524 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4524)

<a id="gate-628f4b23c77e70c6"></a> `TA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4610 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4610)

<a id="gate-a10cf69556ac3a0e"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1421 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1421)

<a id="gate-ddf32fe674ce49fc"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2359 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2359)

<a id="gate-a776c8cc27cb64a4"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3388 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3388)

<a id="gate-570c5edeb6d76d95"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3561 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3561)

<a id="gate-db4f7c246f48497c"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3806 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3806)

<a id="gate-629153574e6d6cb6"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4134 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4134)

<a id="gate-397c6d167f3541a4"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4327 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4327)

<a id="gate-b440e2dd675ea211"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4522 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4522)

<a id="gate-05f2fde646358598"></a> `TA` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4608 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4608)

<a id="gate-0e3c73ed122f04f7"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2683 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2683)

<a id="gate-e5cbd96a8b551609"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2856 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2856)

<a id="gate-23720aa25097deb9"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3101 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3101)

<a id="gate-a3d9d8cadbec4cd6"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3429 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3429)

<a id="gate-fe0a5f382487e776"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3622 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3622)

<a id="gate-f8910a7f4121e523"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3817 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3817)

<a id="gate-4b4d67d19b4d4485"></a> `TA` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3903 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3903)

<a id="gate-74f80d35b8dabbcc"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2683 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2683)

<a id="gate-690f0cc17bbd334d"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 2856 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L2856)

<a id="gate-723951149da49655"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3101 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3101)

<a id="gate-68ba59edf61eb0d6"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3429 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3429)

<a id="gate-38e92edec5bf5adc"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3622 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3622)

<a id="gate-6e8294563f22300b"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3817 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3817)

<a id="gate-635a5bf192057434"></a> `TA` 必须满足寄存器存储条件。 [cutlass@71275920 第 3903 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3903)

<a id="gate-1d83c1b2ddbca107"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1426 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1426)

<a id="gate-3281659ffb87ad4b"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1680 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1680)

<a id="gate-87a65fbd22d56892"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2364 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2364)

<a id="gate-363964133ac69ca8"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 2616 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L2616)

<a id="gate-55a7a72d22481826"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 3565 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L3565)

<a id="gate-a3b1160f69dd3609"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4137)

<a id="gate-63cc3f180a540482"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4330 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4330)

<a id="gate-ac126b841e111d39"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4525 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4525)

<a id="gate-1c3a74c6c2d66827"></a> `TB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 4611 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4611)

<a id="gate-1c52d63f59da7507"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1422 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1422)

<a id="gate-533dd6f44ae2c9ac"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 1676 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1676)

<a id="gate-54d2123100374499"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2360 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2360)

<a id="gate-570a1a307d5a4ef0"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 2612 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L2612)

<a id="gate-5aafe8924fccf255"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3389 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3389)

<a id="gate-d96764211fb8915b"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3562 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3562)

<a id="gate-ff897d9c112adf45"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 3807 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L3807)

<a id="gate-fe016f1aa7254b7a"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4135 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4135)

<a id="gate-5a1af79ecc26cb94"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4328 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4328)

<a id="gate-0ba17365f3a6ced8"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4523 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4523)

<a id="gate-5a5a674911c4e3e6"></a> `TB` 必须满足寄存器存储条件。 [hpc-ops@383b07ad 第 4609 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4609)

<a id="gate-4da83251db4eb96b"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2684 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2684)

<a id="gate-e70928c71ec6fc15"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 2857 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L2857)

<a id="gate-03e358318525f0cb"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3102 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3102)

<a id="gate-ee01db9041cf625a"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3430 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3430)

<a id="gate-7b8297bd5d0295b8"></a> `TB` 必须满足寄存器存储条件。 [cutlass@147f5673 第 3623 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3623)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
