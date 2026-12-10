# SM100 mma · 编译时的形状与类型条件（15）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `tmem_frg::make`

<a id="gate-146cdf398bb7a4a0"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::NonInterleaved`）。 [hpc-ops@383b07ad 第 500 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L500)

<a id="gate-4ae069dc653dc0cc"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::NonInterleaved`）。 [cutlass@147f5673 第 500 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L500)

<a id="gate-e83c5ed207bf90ee"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::NonInterleaved`）。 [cutlass@71275920 第 500 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L500)

<a id="gate-9c2c11eebf492ac9"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 489 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L489)

<a id="gate-ad841d8f258857eb"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [hpc-ops@383b07ad 第 485 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L485)

<a id="gate-b2e0d4adc81655ed"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@147f5673 第 485 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L485)

<a id="gate-aa8ad95741383e0e"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 485 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L485)

<a id="gate-20ea5a95015cd65f"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@e8ecfad7 第 487 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L487)

<a id="gate-09da3007ba78a85f"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [hpc-ops@383b07ad 第 483 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L483)

<a id="gate-d8683b39fc273339"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@147f5673 第 483 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L483)

<a id="gate-1e6ab63470f405d5"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@71275920 第 483 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L483)

## mma_traits_sm100 · `tmem_frg_ws`

<a id="gate-da5901c9459a0516"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@e8ecfad7 第 883 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L883)

<a id="gate-4e08ff297cb86b4a"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [hpc-ops@383b07ad 第 879 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L879)

<a id="gate-0591a69f5d7e4e75"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@147f5673 第 879 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L879)

<a id="gate-29992d2c51ba2b2d"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@71275920 第 879 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L879)

## mma_traits_sm100 · `tmem_frg_ws::make`

<a id="gate-713eda2d420be710"></a> 以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@e8ecfad7 第 918 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L918)

<a id="gate-993e11660559417d"></a> 以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [hpc-ops@383b07ad 第 914 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L914)

<a id="gate-d185aa6141bba44d"></a> 以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@147f5673 第 914 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L914)

<a id="gate-361bfec4ebb81c97"></a> 以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@71275920 第 914 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L914)

<a id="gate-c8e5d89c284e9f99"></a> 以下任选一项：（`N_MMA` 必须等于 `64`）；（`N_MMA` 必须等于 `128`）；（`N_MMA` 必须等于 `256`）。 [cutlass@e8ecfad7 第 920 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L920)

<a id="gate-a6ef85fa4d9e49bd"></a> 以下任选一项：（`N_MMA` 必须等于 `64`）；（`N_MMA` 必须等于 `128`）；（`N_MMA` 必须等于 `256`）。 [hpc-ops@383b07ad 第 916 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L916)

<a id="gate-67d03259acc052c6"></a> 以下任选一项：（`N_MMA` 必须等于 `64`）；（`N_MMA` 必须等于 `128`）；（`N_MMA` 必须等于 `256`）。 [cutlass@147f5673 第 916 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L916)

<a id="gate-19fca946f9db7db2"></a> 以下任选一项：（`N_MMA` 必须等于 `64`）；（`N_MMA` 必须等于 `128`）；（`N_MMA` 必须等于 `256`）。 [cutlass@71275920 第 916 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L916)

<a id="gate-97518f6261471f47"></a> `N_SM` 必须等于 `1`。 [cutlass@e8ecfad7 第 916 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L916)

<a id="gate-d61286cbd010f364"></a> `N_SM` 必须等于 `1`。 [hpc-ops@383b07ad 第 912 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L912)

<a id="gate-266687ad604e1f91"></a> `N_SM` 必须等于 `1`。 [cutlass@147f5673 第 912 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L912)

<a id="gate-57777d6c58207fbf"></a> `N_SM` 必须等于 `1`。 [cutlass@71275920 第 912 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L912)

<a id="gate-2e1779d4547e56b0"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 904 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L904)

<a id="gate-9c4cbec6b2556846"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [hpc-ops@383b07ad 第 900 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L900)

<a id="gate-c91b85b621f94fa3"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@147f5673 第 900 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L900)

<a id="gate-86b9defd99bbea91"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 900 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L900)

<a id="gate-e6f1dffa5efcd371"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@e8ecfad7 第 902 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L902)

<a id="gate-0e74acb6e1090b8c"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [hpc-ops@383b07ad 第 898 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L898)

<a id="gate-71679b6dade9268a"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@147f5673 第 898 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L898)

<a id="gate-c878c032192413ca"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@71275920 第 898 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L898)

## mma_traits_sm100 · `tmem_sf_frg::make`

<a id="gate-1506a2c463d9d20a"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，同时满足：（`Is_SFA` 必须为假）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::ScaleFactorDuplicated2by2`）。 [cutlass@e8ecfad7 第 866 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L866)

<a id="gate-4812d47abd1a98d6"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，同时满足：（`Is_SFA` 必须为假）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::ScaleFactorDuplicated2by2`）。 [hpc-ops@383b07ad 第 862 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L862)

<a id="gate-8e1f518f3dec8576"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，同时满足：（`Is_SFA` 必须为假）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::ScaleFactorDuplicated2by2`）。 [cutlass@147f5673 第 862 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L862)

<a id="gate-e6b786c54a7f213b"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，同时满足：（`Is_SFA` 必须为假）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::ScaleFactorDuplicated2by2`）。 [cutlass@71275920 第 862 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L862)

<a id="gate-83152f47f6e7550b"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，`N_SM` 必须等于 `2`。 [cutlass@e8ecfad7 第 867 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L867)

<a id="gate-075bf403f7e3d7dd"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，`N_SM` 必须等于 `2`。 [hpc-ops@383b07ad 第 863 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L863)

<a id="gate-7f60ff1ea4308716"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，`N_SM` 必须等于 `2`。 [cutlass@147f5673 第 863 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L863)

<a id="gate-c5658d166d2bb99f"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，`N_SM` 必须等于 `2`。 [cutlass@71275920 第 863 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L863)

<a id="gate-b6f9c8aced4ae061"></a> `R` 最小为 `3`。 [cutlass@e8ecfad7 第 845 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L845)

<a id="gate-a0a79dfa455896f5"></a> `R` 最小为 `3`。 [hpc-ops@383b07ad 第 841 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L841)

<a id="gate-2171fd18e67dd8c4"></a> `R` 最小为 `3`。 [cutlass@147f5673 第 841 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L841)

<a id="gate-d3b2b2a9d157d575"></a> `R` 最小为 `3`。 [cutlass@71275920 第 841 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L841)

<a id="gate-5bbe8124e1d23e29"></a> `R_MMA_K` 必须等于 `2`。 [cutlass@e8ecfad7 第 846 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L846)

<a id="gate-46fa60a670958cc3"></a> `R_MMA_K` 必须等于 `2`。 [hpc-ops@383b07ad 第 842 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L842)

<a id="gate-336459dcb8f79e43"></a> `R_MMA_K` 必须等于 `2`。 [cutlass@147f5673 第 842 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L842)

<a id="gate-e97cfea571973fce"></a> `R_MMA_K` 必须等于 `2`。 [cutlass@71275920 第 842 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L842)

<a id="gate-b8ebeee190f897f2"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 835 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L835)

<a id="gate-18d5539398c19cd8"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [hpc-ops@383b07ad 第 831 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L831)

<a id="gate-2bf89762e954f2f3"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@147f5673 第 831 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L831)

<a id="gate-ea7a684cf9e77e1b"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 831 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L831)

## sm100_umma_ext · `MMA_Traits<SM100_MMA_TF32_TS_MASK02<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-47b73c09ea58d00a"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cuLA@6cacc37f 第 154 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L154)

## sm100_umma_ext · `MMA_Traits<SM100_MMA_TF32_TS_MASK02<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-d1db639dc193c10d"></a> `TB` 必须满足寄存器存储条件。 [cuLA@6cacc37f 第 187 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L187)

<a id="gate-b35c05be8adfb87d"></a> `TA` 必须满足Tensor Memory条件。 [cuLA@6cacc37f 第 186 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L186)

<a id="gate-74c9a54c0ad009e2"></a> `TC` 必须满足Tensor Memory条件。 [cuLA@6cacc37f 第 188 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L188)

<a id="gate-63b10698d68a0990"></a> `TD` 必须满足Tensor Memory条件。 [cuLA@6cacc37f 第 185 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L185)

## sm100_umma_ext · `MMA_Traits<SM100_MMA_TF32_TS_MASK13<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-679d9e05d834fafb"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cuLA@6cacc37f 第 216 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L216)

## sm100_umma_ext · `MMA_Traits<SM100_MMA_TF32_TS_MASK13<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-4d5d61f2900df419"></a> `TB` 必须满足寄存器存储条件。 [cuLA@6cacc37f 第 249 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L249)

<a id="gate-ae0a137dd27dd112"></a> `TA` 必须满足Tensor Memory条件。 [cuLA@6cacc37f 第 248 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L248)

<a id="gate-65ed5a73aae588f8"></a> `TC` 必须满足Tensor Memory条件。 [cuLA@6cacc37f 第 250 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L250)

<a id="gate-09c02c98bc6b5a5a"></a> `TD` 必须满足Tensor Memory条件。 [cuLA@6cacc37f 第 247 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L247)

## sm100_umma_ext · `SM100_MMA_TF32_TS_MASK02`

<a id="gate-5bc5afb87b20d73d"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cuLA@6cacc37f 第 36 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L36)

<a id="gate-f3a50cf83042f1d8"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cuLA@6cacc37f 第 34 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L34)

<a id="gate-7f8bbc3444c89f92"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cuLA@6cacc37f 第 40 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L40)

## sm100_umma_ext · `SM100_MMA_TF32_TS_MASK13`

<a id="gate-e8664811f7ebfcbe"></a> 以下任选一项：（同时满足：（`M` 必须等于 `64`）；（`N` 可被 `8` 整除）；（`8` 最大为 `N`）；（`N` 最大为 `256`））；（同时满足：（`M` 必须等于 `128`）；（`N` 可被 `16` 整除）；（`16` 最大为 `N`）；（`N` 最大为 `256`））。 [cuLA@6cacc37f 第 94 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L94)

<a id="gate-1e85a2493a7525de"></a> 以下任选一项：（`M` 必须等于 `64`）；（`M` 必须等于 `128`）。 [cuLA@6cacc37f 第 92 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L92)

<a id="gate-1f215a9db788d2e3"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cuLA@6cacc37f 第 98 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/sm100_umma_ext.hpp#L98)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
