# SM100 mma · 编译时的形状与类型条件（14）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-0558655e2423122e"></a> `TD` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1200 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1200)

<a id="gate-7d5130c8c003f751"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@147f5673 第 1200 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L1200)

<a id="gate-800c9dcfd98c2da6"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1200 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L1200)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_TS_INTERLEAVED_CF32CTF32CTF32CF32_TN< M, N, a_major, b_major, a_neg, b_neg, c_sat>>`

<a id="gate-3b93bc51cc7d055d"></a> `a_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 1930 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1930)

<a id="gate-14445dcba8416058"></a> `a_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 1926 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1926)

<a id="gate-df5c322b79ffdcf4"></a> `b_major` 必须等于 `UMMA::Major::K`。 [cutlass@e8ecfad7 第 1931 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1931)

<a id="gate-d713a42cbe72db15"></a> `b_major` 必须等于 `UMMA::Major::K`。 [hpc-ops@383b07ad 第 1927 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1927)

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_TS_SCALED<a_type, b_type, c_type, M, N, a_major, b_major, ScaleC, a_neg, b_neg, c_sat>>`

<a id="gate-768bc7c76076748b"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [cutlass@e8ecfad7 第 1470 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L1470)

<a id="gate-8b909ba2fc369983"></a> 同时满足：（`sizeof_bits_v<a_type>` 必须等于 `sizeof_bits_v<b_type>`）；（`sizeof_bits_v<b_type>` 必须等于 `32`）。 [hpc-ops@383b07ad 第 1466 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L1466)

## mma_traits_sm100 · `MMA_Traits<SM103::SM103_MXF4_ULTRA_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`

<a id="gate-ddb8c9fe2b4b6688"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [cutlass@e8ecfad7 第 4662 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L4662)

<a id="gate-0c70ea676d0309c5"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [hpc-ops@383b07ad 第 4660 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L4660)

<a id="gate-ad0c0210d9565a9b"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [cutlass@147f5673 第 3955 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L3955)

<a id="gate-f28f813cfda5d27a"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [cutlass@71275920 第 3955 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L3955)

## mma_traits_sm100 · `MakeTensor<UMMA::smem_desc<MajorMode>>::operator()`

<a id="gate-094f8280bcf461ac"></a> `TEngine` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L377)

<a id="gate-10d8276c509d6a36"></a> `TEngine` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 373 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L373)

<a id="gate-75044dd232b3933c"></a> `TEngine` 必须满足共享内存条件。 [cutlass@147f5673 第 373 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L373)

<a id="gate-bc61e4cf5a627516"></a> `TEngine` 必须满足共享内存条件。 [cutlass@71275920 第 373 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L373)

## mma_traits_sm100 · `MakeTensor<UMMA::sparse_smem_desc<MajorMode>>::operator()`

<a id="gate-d532dcdf2f40a409"></a> `TEngine` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 394 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L394)

<a id="gate-fc26e4272707b25b"></a> `TEngine` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 390 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L390)

<a id="gate-9f774d8f19d83cc5"></a> `TEngine` 必须满足共享内存条件。 [cutlass@147f5673 第 390 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L390)

<a id="gate-bcbc8896e3ed5f6c"></a> `TEngine` 必须满足共享内存条件。 [cutlass@71275920 第 390 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L390)

<a id="gate-dd77c4a771e01a0a"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [cutlass@e8ecfad7 第 395 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L395)

<a id="gate-26f584ed12cd0f14"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [hpc-ops@383b07ad 第 391 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L391)

<a id="gate-0c1c349cee98fe93"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [cutlass@147f5673 第 391 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L391)

<a id="gate-948f41a3b103f0a9"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [cutlass@71275920 第 391 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L391)

## mma_traits_sm100 · `tmem_e_frg::make`

<a id="gate-d6b31f2e395e5084"></a> `M_MMA` 必须等于 `128`。 [cutlass@e8ecfad7 第 609 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L609)

<a id="gate-3611b223e5764d37"></a> `M_MMA` 必须等于 `128`。 [hpc-ops@383b07ad 第 605 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L605)

<a id="gate-9ab3f0c97bced27f"></a> `M_MMA` 必须等于 `128`。 [cutlass@147f5673 第 605 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L605)

<a id="gate-12c6eb639434e20a"></a> `M_MMA` 必须等于 `128`。 [cutlass@71275920 第 605 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L605)

<a id="gate-6b36b0f8a17fa3d8"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 4)` 生效时，`N_MMA` 必须等于 `128`。 [cutlass@e8ecfad7 第 660 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L660)

<a id="gate-beb04331ca1d2635"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 4)` 生效时，`N_MMA` 必须等于 `128`。 [hpc-ops@383b07ad 第 656 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L656)

<a id="gate-907681514e60652c"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 4)` 生效时，`N_MMA` 必须等于 `128`。 [cutlass@147f5673 第 656 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L656)

<a id="gate-f51e3ec600cea964"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 4)` 生效时，`N_MMA` 必须等于 `128`。 [cutlass@71275920 第 656 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L656)

<a id="gate-37d27f24a2cea1b9"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@e8ecfad7 第 619 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L619)

<a id="gate-8fabf3b690080d63"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [hpc-ops@383b07ad 第 615 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L615)

<a id="gate-c2315eb786b9d3f2"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@147f5673 第 615 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L615)

<a id="gate-3faacb70799ed7a1"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@71275920 第 615 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L615)

<a id="gate-ab437d608af4db64"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@e8ecfad7 第 631 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L631)

<a id="gate-15dda61f3fff950c"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [hpc-ops@383b07ad 第 627 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L627)

<a id="gate-aec42ccef4187c6b"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@147f5673 第 627 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L627)

<a id="gate-9b8e12461d19c1f1"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@71275920 第 627 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L627)

<a id="gate-89b4a79ae8c531c0"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@e8ecfad7 第 644 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L644)

<a id="gate-e468486463b00d6b"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [hpc-ops@383b07ad 第 640 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L640)

<a id="gate-a1d90bf9cdb501fb"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@147f5673 第 640 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L640)

<a id="gate-76f78c52f828d87c"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@71275920 第 640 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L640)

<a id="gate-ebbcb9c51d37857b"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 604 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L604)

<a id="gate-15098b3b95d703c7"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [hpc-ops@383b07ad 第 600 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L600)

<a id="gate-9690634aebfa7b44"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@147f5673 第 600 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L600)

<a id="gate-3a0e08c5545d4824"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 600 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L600)

## mma_traits_sm100 · `tmem_e_frg_ws::make`

<a id="gate-152c883b59c343a2"></a> 以下任选一项：（`M_MMA` 必须等于 `128`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `32`）。 [cutlass@e8ecfad7 第 687 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L687)

<a id="gate-ff5474456723fae7"></a> 以下任选一项：（`M_MMA` 必须等于 `128`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `32`）。 [hpc-ops@383b07ad 第 683 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L683)

<a id="gate-0b711357f30d189b"></a> 以下任选一项：（`M_MMA` 必须等于 `128`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `32`）。 [cutlass@147f5673 第 683 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L683)

<a id="gate-0e881e0fd708f78c"></a> 以下任选一项：（`M_MMA` 必须等于 `128`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `32`）。 [cutlass@71275920 第 683 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L683)

<a id="gate-9d4710dccafc3f9a"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@e8ecfad7 第 698 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L698)

<a id="gate-466375b15aefa591"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [hpc-ops@383b07ad 第 694 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L694)

<a id="gate-5f7502edaf536fd8"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@147f5673 第 694 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L694)

<a id="gate-30904168f5bb9a34"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@71275920 第 694 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L694)

<a id="gate-1f505c05ac88ef77"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@e8ecfad7 第 736 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L736)

<a id="gate-6fbb66023db7c2ff"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [hpc-ops@383b07ad 第 732 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L732)

<a id="gate-a660631affe438bb"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@147f5673 第 732 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L732)

<a id="gate-6e30738fd52c829b"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@71275920 第 732 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L732)

<a id="gate-5d34d95c4c756edf"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@e8ecfad7 第 774 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L774)

<a id="gate-13e7ebee55db0434"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [hpc-ops@383b07ad 第 770 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L770)

<a id="gate-17e19d123e1fb593"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@147f5673 第 770 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L770)

<a id="gate-54886a89fbaf9be8"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@71275920 第 770 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L770)

<a id="gate-681bf9f01ff41e4a"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 730 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L730)

<a id="gate-b3e7c4b205bfd1c2"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 768 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L768)

<a id="gate-5526d9107337def0"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 806 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L806)

<a id="gate-86472882347f4ce2"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 810 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L810)

<a id="gate-f99f2f4d02d36b15"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 726 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L726)

<a id="gate-7eb88b70eb8426b4"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 764 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L764)

<a id="gate-c26554480f70c86c"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 802 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L802)

<a id="gate-92ad28a2713d1900"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [hpc-ops@383b07ad 第 806 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L806)

<a id="gate-24f971d24dbcf225"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 726 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L726)

<a id="gate-31cec5de969d7c0e"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 764 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L764)

<a id="gate-e145137bc91e99bd"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 802 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L802)

<a id="gate-f608aa2dda423012"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 806 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L806)

<a id="gate-789217c1e2646b28"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 726 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L726)

<a id="gate-a45b9fa327c2e533"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 764 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L764)

<a id="gate-a1c9c7a7122196d0"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 802 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L802)

<a id="gate-bf25c90fb5390776"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 806 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L806)

<a id="gate-a62ac3d3e76cedc7"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@e8ecfad7 第 682 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L682)

<a id="gate-1df58696e180083c"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [hpc-ops@383b07ad 第 678 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L678)

<a id="gate-97855d522bb61bbe"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@147f5673 第 678 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L678)

<a id="gate-a1bb010d5f00080c"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@71275920 第 678 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L678)

## mma_traits_sm100 · `tmem_frg`

<a id="gate-6fd8c3960de26ab1"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@e8ecfad7 第 468 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L468)

<a id="gate-83d3e963d3026b6b"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [hpc-ops@383b07ad 第 464 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L464)

<a id="gate-f91ceb21e774e375"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@147f5673 第 464 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L464)

<a id="gate-d8821b5404818595"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@71275920 第 464 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L464)

## mma_traits_sm100 · `tmem_frg::make`

<a id="gate-c3d1d2f4c9590fcc"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@e8ecfad7 第 538 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L538)

<a id="gate-39a1152fd038d2ad"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [hpc-ops@383b07ad 第 534 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L534)

<a id="gate-b2430a9cc03db80d"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@147f5673 第 534 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L534)

<a id="gate-9097a6fbd1172928"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@71275920 第 534 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L534)

<a id="gate-97e27f847d97ab8b"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@e8ecfad7 第 506 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L506)

<a id="gate-2911bcbaa9e53a27"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [hpc-ops@383b07ad 第 502 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L502)

<a id="gate-66d89c7516fa6888"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@147f5673 第 502 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L502)

<a id="gate-848e50179c82aba4"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@71275920 第 502 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L502)

<a id="gate-89b3759ce9038572"></a> 以下任选一项：（`N_SM` 必须等于 `1`）；（`N_SM` 必须等于 `2`）。 [cutlass@e8ecfad7 第 501 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L501)

<a id="gate-d505b2556d458e43"></a> 以下任选一项：（`N_SM` 必须等于 `1`）；（`N_SM` 必须等于 `2`）。 [hpc-ops@383b07ad 第 497 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L497)

<a id="gate-2d3a772353ea0c8d"></a> 以下任选一项：（`N_SM` 必须等于 `1`）；（`N_SM` 必须等于 `2`）。 [cutlass@147f5673 第 497 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L497)

<a id="gate-1937ef30c9f0af2c"></a> 以下任选一项：（`N_SM` 必须等于 `1`）；（`N_SM` 必须等于 `2`）。 [cutlass@71275920 第 497 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L497)

<a id="gate-0191bc7df77e26fa"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)，条件分支 (M_MMA == 32)` 生效时，`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`。 [cutlass@e8ecfad7 第 542 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L542)

<a id="gate-41f9e7bd5bc35d48"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)，条件分支 (M_MMA == 32)` 生效时，`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`。 [hpc-ops@383b07ad 第 538 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L538)

<a id="gate-73191d1ac9535415"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)，条件分支 (M_MMA == 32)` 生效时，`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`。 [cutlass@147f5673 第 538 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L538)

<a id="gate-768e1642ebd35189"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)，条件分支 (M_MMA == 32)` 生效时，`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`。 [cutlass@71275920 第 538 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L538)

<a id="gate-474fd6dc75dc315c"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Duplicated`）。 [cutlass@e8ecfad7 第 536 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L536)

<a id="gate-c2b6016d17d9c70d"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Duplicated`）。 [hpc-ops@383b07ad 第 532 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/mma_traits_sm100.hpp#L532)

<a id="gate-7bd239c98c6c4000"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Duplicated`）。 [cutlass@147f5673 第 532 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/mma_traits_sm100.hpp#L532)

<a id="gate-18220738aa442140"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Duplicated`）。 [cutlass@71275920 第 532 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/mma_traits_sm100.hpp#L532)

<a id="gate-24e12e9a36d04ee4"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::NonInterleaved`）。 [cutlass@e8ecfad7 第 504 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm100.hpp#L504)

[返回SM100 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
