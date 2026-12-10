# SM100 gemm · 编译时的形状与类型条件（7）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_traits_sm100 · `MMA_Traits<SM100_MMA_TF32_TS<a_type, b_type, c_type, M, N, a_major, b_major, a_neg, b_neg, c_sat>>::mma_unpack`

<a id="gate-778da197376f5432"></a> `TA` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1168 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1168)

<a id="gate-15b41986d41c2246"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1203 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1203)

<a id="gate-0aeb2bb246232902"></a> `TC` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1170 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1170)

<a id="gate-4e41e8960e4c84da"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 1200 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L1200)

<a id="gate-e9c77f20993521b4"></a> `TD` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 1167 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L1167)

## mma_traits_sm100 · `MMA_Traits<SM103::SM103_MXF4_ULTRA_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`

<a id="gate-c0edfbc8d8a3e3af"></a> 同时满足：（`a_major` 必须等于 `UMMA::Major::K`）；（`b_major` 必须等于 `UMMA::Major::K`）。 [cutlass@f3fde583 第 3955 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3955)

## mma_traits_sm100 · `MakeTensor<UMMA::smem_desc<MajorMode>>::operator()`

<a id="gate-4bcb15638495ccc1"></a> `TEngine` 必须满足共享内存条件。 [cutlass@f3fde583 第 373 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L373)

<a id="gate-27867b251c507e8f"></a> `TEngine` 必须满足共享内存条件。 [cutlass@df18f5e4 第 343 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L343)

## mma_traits_sm100 · `MakeTensor<UMMA::sparse_smem_desc<MajorMode>>::operator()`

<a id="gate-7b8b45448e8efcba"></a> `TEngine` 必须满足共享内存条件。 [cutlass@f3fde583 第 390 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L390)

<a id="gate-302dcfa72b00d075"></a> `TEngine` 必须满足共享内存条件。 [cutlass@df18f5e4 第 360 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L360)

<a id="gate-8d1f97d525908c47"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [cutlass@f3fde583 第 391 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L391)

<a id="gate-0af8ae78d6bf024f"></a> `typename TEngine::value_type` 必须满足稀疏元素类型条件。 [cutlass@df18f5e4 第 361 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L361)

## mma_traits_sm100 · `tmem_e_frg::make`

<a id="gate-1284fbd5bdda9e3c"></a> `M_MMA` 必须等于 `128`。 [cutlass@f3fde583 第 605 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L605)

<a id="gate-1b272817f14d2e6d"></a> `M_MMA` 必须等于 `128`。 [cutlass@df18f5e4 第 572 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L572)

<a id="gate-380017923d723a4c"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 4)` 生效时，`N_MMA` 必须等于 `128`。 [cutlass@f3fde583 第 656 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L656)

<a id="gate-140f0fa70a3b3c16"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 4)` 生效时，`N_MMA` 必须等于 `128`。 [cutlass@df18f5e4 第 623 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L623)

<a id="gate-b87602e9f60fe919"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@f3fde583 第 615 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L615)

<a id="gate-bc148ee95ef30483"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@df18f5e4 第 582 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L582)

<a id="gate-8ab6c2dfab7d8179"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@f3fde583 第 627 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L627)

<a id="gate-00fc9d8f6a09dd5a"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@df18f5e4 第 594 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L594)

<a id="gate-44e160f1be3cb0e2"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@f3fde583 第 640 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L640)

<a id="gate-5e3f2557b534ad18"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@df18f5e4 第 607 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L607)

<a id="gate-5b3bca7b8bd680e9"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 600 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L600)

<a id="gate-9f94754f170c2f9a"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 567 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L567)

## mma_traits_sm100 · `tmem_e_frg_ws::make`

<a id="gate-cd850a0e43ebbf4c"></a> 以下任选一项：（`M_MMA` 必须等于 `128`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `32`）。 [cutlass@f3fde583 第 683 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L683)

<a id="gate-c414082a8232f7f0"></a> 以下任选一项：（`M_MMA` 必须等于 `128`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `32`）。 [cutlass@df18f5e4 第 650 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L650)

<a id="gate-1b5893262e1afedf"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@f3fde583 第 694 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L694)

<a id="gate-71395bc58ed81c4d"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)` 生效时，`N_MMA` 必须等于 `16`。 [cutlass@df18f5e4 第 661 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L661)

<a id="gate-6b5973d9e83fbba6"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@f3fde583 第 732 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L732)

<a id="gate-87dfd2e6176aab0a"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)` 生效时，`N_MMA` 必须等于 `32`。 [cutlass@df18f5e4 第 699 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L699)

<a id="gate-618d3a52bbe39b70"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@f3fde583 第 770 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L770)

<a id="gate-539f4ef3616f9c75"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)` 生效时，`N_MMA` 必须等于 `64`。 [cutlass@df18f5e4 第 737 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L737)

<a id="gate-cf10c4e821583fbf"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 726 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L726)

<a id="gate-4beb9e3ab83aa16b"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 764 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L764)

<a id="gate-4a7b355759f32b61"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 802 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L802)

<a id="gate-9b2658dd66b15fd0"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 806 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L806)

<a id="gate-4f26ea720af24b6b"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 693 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L693)

<a id="gate-09a009ddd4cac2d4"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 731 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L731)

<a id="gate-ecb484e05e02e323"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，条件分支 (M_MMA == 128)，前项的 else 分支，条件分支 (M_MMA == 64)，前项的 else 分支，条件分支 (M_MMA == 32)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 769 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L769)

<a id="gate-3daffecd37a25e8f"></a> 当 `条件分支 (sizeof_bits<ValueType>::value == 32)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 16)，前项的 else 分支，条件分支 (sizeof_bits<ValueType>::value == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 773 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L773)

<a id="gate-fdeee2da7ea613df"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 678 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L678)

<a id="gate-5ab2b2cb27b6005b"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 645 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L645)

## mma_traits_sm100 · `tmem_frg`

<a id="gate-4e7039805bb5da35"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@f3fde583 第 464 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L464)

<a id="gate-20eaedad60b6cfef"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@df18f5e4 第 431 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L431)

## mma_traits_sm100 · `tmem_frg::make`

<a id="gate-d88910144b5b2169"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@f3fde583 第 534 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L534)

<a id="gate-3e7ad4e31dd787e7"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@df18f5e4 第 501 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L501)

<a id="gate-4c2a67635e7ef6c4"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@f3fde583 第 502 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L502)

<a id="gate-0993923a8ce303d6"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@df18f5e4 第 469 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L469)

<a id="gate-a1e17245b098a0f2"></a> 以下任选一项：（`N_SM` 必须等于 `1`）；（`N_SM` 必须等于 `2`）。 [cutlass@f3fde583 第 497 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L497)

<a id="gate-f6a35d4059f908f7"></a> 以下任选一项：（`N_SM` 必须等于 `1`）；（`N_SM` 必须等于 `2`）。 [cutlass@df18f5e4 第 464 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L464)

<a id="gate-b0997911ab670957"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)，条件分支 (M_MMA == 32)` 生效时，`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`。 [cutlass@f3fde583 第 538 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L538)

<a id="gate-c7f3453f97d9d50e"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)，条件分支 (M_MMA == 32)` 生效时，`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`。 [cutlass@df18f5e4 第 505 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L505)

<a id="gate-310ee277cb96b605"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Duplicated`）。 [cutlass@f3fde583 第 532 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L532)

<a id="gate-724a6a5f16f93297"></a> 当 `条件分支 (N_SM == 1)，前项的 else 分支，条件分支 (N_SM == 2)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Duplicated`）。 [cutlass@df18f5e4 第 499 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L499)

<a id="gate-98cb0eb3b3f9e86e"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::NonInterleaved`）。 [cutlass@f3fde583 第 500 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L500)

<a id="gate-0d67d400205387ff"></a> 当 `条件分支 (N_SM == 1)` 生效时，以下任选一项：（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::Interleaved`）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::NonInterleaved`）。 [cutlass@df18f5e4 第 467 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L467)

<a id="gate-1aae0486d88fc525"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 485 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L485)

<a id="gate-f7b997359a5dbdff"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 452 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L452)

<a id="gate-3c7b1c72b3a130d2"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@f3fde583 第 483 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L483)

<a id="gate-5bbab349b2ae9a04"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@df18f5e4 第 450 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L450)

## mma_traits_sm100 · `tmem_frg_ws`

<a id="gate-98ae349a0fa19604"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@f3fde583 第 879 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L879)

<a id="gate-2833b60dd1763191"></a> `sizeof_bits_v<ValueType>` 最大为 `sizeof_bits_v<StorageType>`。 [cutlass@df18f5e4 第 846 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L846)

## mma_traits_sm100 · `tmem_frg_ws::make`

<a id="gate-bbc2dbc94cc5afe7"></a> 以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@f3fde583 第 914 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L914)

<a id="gate-69cb4f818d382544"></a> 以下任选一项：（`M_MMA` 必须等于 `32`）；（`M_MMA` 必须等于 `64`）；（`M_MMA` 必须等于 `128`）。 [cutlass@df18f5e4 第 881 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L881)

<a id="gate-bf0100ad501a447a"></a> 以下任选一项：（`N_MMA` 必须等于 `64`）；（`N_MMA` 必须等于 `128`）；（`N_MMA` 必须等于 `256`）。 [cutlass@f3fde583 第 916 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L916)

<a id="gate-8be22c135cce926a"></a> 以下任选一项：（`N_MMA` 必须等于 `64`）；（`N_MMA` 必须等于 `128`）；（`N_MMA` 必须等于 `256`）。 [cutlass@df18f5e4 第 883 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L883)

<a id="gate-b680e1aceba74eb1"></a> `N_SM` 必须等于 `1`。 [cutlass@f3fde583 第 912 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L912)

<a id="gate-ae9216f700e163e2"></a> `N_SM` 必须等于 `1`。 [cutlass@df18f5e4 第 879 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L879)

<a id="gate-d3e6c8f9d28ae429"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 900 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L900)

<a id="gate-54d6e0ab7dd9fa4f"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 867 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L867)

<a id="gate-e2df87029bbe3464"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@f3fde583 第 898 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L898)

<a id="gate-d90ede7a38663610"></a> `size(tmem_shape)*Int<int(sizeof_bits_v<StorageType>)>{}` 最大为 `TMEM::MAX_CAPACITY_BITS{}`。 [cutlass@df18f5e4 第 865 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L865)

## mma_traits_sm100 · `tmem_sf_frg::make`

<a id="gate-f8ae150134ced9de"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，同时满足：（`Is_SFA` 必须为假）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::ScaleFactorDuplicated2by2`）。 [cutlass@f3fde583 第 862 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L862)

<a id="gate-e9a14da8bf0ea8c9"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，同时满足：（`Is_SFA` 必须为假）；（`TmemAlloc` 必须等于 `UMMA::TmemAllocMode::ScaleFactorDuplicated2by2`）。 [cutlass@df18f5e4 第 829 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L829)

<a id="gate-031504fc8928156c"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，`N_SM` 必须等于 `2`。 [cutlass@f3fde583 第 863 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L863)

<a id="gate-7a5d1f0f97292037"></a> 当 `条件分支 (Is_SFA &#124;&#124; (!Is_SFA && TmemAlloc == UMMA::TmemAllocMode::ScaleFactorDuplicated4by1))，前项的 else 分支` 生效时，`N_SM` 必须等于 `2`。 [cutlass@df18f5e4 第 830 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L830)

<a id="gate-d76167bffd7f9895"></a> `R` 最小为 `3`。 [cutlass@f3fde583 第 841 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L841)

<a id="gate-b5eefc5f96e1a73c"></a> `R` 最小为 `3`。 [cutlass@df18f5e4 第 808 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L808)

<a id="gate-bbe6da8dedcf846b"></a> `R_MMA_K` 必须等于 `2`。 [cutlass@f3fde583 第 842 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L842)

<a id="gate-af1958f8c5937d1b"></a> `R_MMA_K` 必须等于 `2`。 [cutlass@df18f5e4 第 809 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L809)

<a id="gate-6f62750b6d98286c"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@f3fde583 第 831 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L831)

<a id="gate-fcaa8e987488c14d"></a> `rank<0>(tmem_shape)` 必须等于 `Int<2>{}`。 [cutlass@df18f5e4 第 798 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L798)

## sm100_blockscaled_layout · `Sm100BlockScaledOutputConfig`

<a id="gate-43d496b141e07fad"></a> `major` 必须等于 `UMMA::Major::K`。 [cutlass@df18f5e4 第 196 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L196)

## sm100_blockwise_scale_layout · `Sm100BlockwiseScaleConfig::smem_atom_layoutSFA`

<a id="gate-6080180aafab462a"></a> `CtaShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 77 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockwise_scale_layout.hpp#L77)

## sm100_blockwise_scale_layout · `Sm100BlockwiseScaleConfig::smem_atom_layoutSFB`

<a id="gate-ce976335fdc6ecf4"></a> `CtaShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 107 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockwise_scale_layout.hpp#L107)

## sm100_fmha_bwd_kernel_tma_warpspecialized · `Sm100FmhaBwdKernelTmaWarpSpecialized`

<a id="gate-f7910c58a54e90a1"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 280 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L280)

<a id="gate-811ee5e1e23e005b"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@f3fde583 第 81 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L81)

<a id="gate-73c92f280698b159"></a> `TileShapeK`、`_128` 必须满足“类型相同”。 [cutlass@f3fde583 第 66 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L66)

<a id="gate-f3215ef327da296a"></a> `TileShapeQ`、`_128` 必须满足“类型相同”。 [cutlass@f3fde583 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L64)

## sm100_fmha_bwd_kernel_tma_warpspecialized · `Sm100FmhaBwdKernelTmaWarpSpecialized::RegisterAllocation`

<a id="gate-c713f8cf45ce8cc8"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [cutlass@f3fde583 第 107 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L107)

## sm100_fmha_bwd_mla_kernel_tma_warpspecialized · `Sm100FmhaBwdMlaKernelTmaWarpSpecialized`

<a id="gate-0238bc4d7d9e20f9"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 285 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L285)

<a id="gate-0ba7f6e158a02636"></a> `TileShapeQ{}` 可被 `NumThreadsPerWarp` 整除。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L93)

<a id="gate-d1e043a63c9fde11"></a> `static_cast<int>(TmemAllocation::kTotal)` 最大为 `TmemAllocator::Sm100TmemCapacityColumns`。 [cutlass@f3fde583 第 79 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L79)

## sm100_fmha_bwd_mla_kernel_tma_warpspecialized · `Sm100FmhaBwdMlaKernelTmaWarpSpecialized::RegisterAllocation`

<a id="gate-82bc4bf8f57eb0a8"></a> `kWarpgroup0 + 2 * kWarpgroup1 + kWarpgroup2` 最大为 `512`。 [cutlass@f3fde583 第 108 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_mla_kernel_tma_warpspecialized.hpp#L108)

## sm100_fmha_fwd_kernel_tma_warpspecialized · `Sm100FmhaFwdKernelTmaWarpspecialized`

<a id="gate-1fca48c6b115f9b6"></a> `NumWarpsEpilogue` 必须等于 `CollectiveEpilogue::NumWarpsEpilogue`。 [cutlass@f3fde583 第 151 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L151)

<a id="gate-9c0ca0c1f1485450"></a> `NumWarpsLoad` 必须等于 `CollectiveEpilogue::NumWarpsLoad`。 [cutlass@f3fde583 第 152 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L152)

## sm100_fmha_fwd_kernel_tma_warpspecialized · `Sm100FmhaFwdKernelTmaWarpspecialized::operator()`

<a id="gate-5bee4998514f6e21"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@f3fde583 第 513 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L513)

<a id="gate-c421ecb73da05af5"></a> 当 `条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@df18f5e4 第 417 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L417)

<a id="gate-cc36a8a74a94b20a"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@f3fde583 第 621 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L621)

<a id="gate-598c648cc08f98c7"></a> 当 `条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@df18f5e4 第 503 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_fwd_kernel_tma_warpspecialized.hpp#L503)

## sm100_fmha_gen_kernel_warpspecialized · `Sm100FmhaGenKernelWarpspecialized::operator()`

<a id="gate-4edae1c7c834b348"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@f3fde583 第 477 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L477)

<a id="gate-08b57edb37baca78"></a> 当 `条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，条件分支 (NumWarpsEpilogue == 0)` 生效时，`NumWarpsCorrection` 必须等于 `1`。 [cutlass@df18f5e4 第 474 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L474)

<a id="gate-6929864d53f937bb"></a> 当 `编译分支 (! defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && ! defined(CUTLASS_ARCH_MMA_SM100F_ENABLED))，前项的 else 分支，条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@f3fde583 第 563 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L563)

<a id="gate-830311a7b94985be"></a> 当 `条件分支 (role == WarpRole::Softmax0 &#124;&#124; role == WarpRole::Softmax1)，前项的 else 分支，条件分支 (role == WarpRole::Correction)，前项的 else 分支，条件分支 (role == WarpRole::MMA)，前项的 else 分支，条件分支 (role == WarpRole::Load)，前项的 else 分支，条件分支 (role == WarpRole::Epilogue)` 生效时，`NumWarpsEpilogue` 最大为 `1`。 [cutlass@df18f5e4 第 560 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L560)

## sm100_fmha_gen_kernel_warpspecialized · `Sm100FmhaGenKernelWarpspecialized::to_underlying_arguments`

<a id="gate-d9821b419072eba7"></a> `get<0>(args.problem_shape)` 必须等于 `_1{}`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L207)

<a id="gate-235ed011153be399"></a> `get<0>(args.problem_shape)` 必须等于 `_1{}`。 [cutlass@df18f5e4 第 207 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/kernel/sm100_fmha_gen_kernel_warpspecialized.hpp#L207)

## sm100_fmha_mla_reduction · `Sm100FmhaMlaReductionKernel`

<a id="gate-ea0364970356c64c"></a> `kHeadDimLatent` 可被 `MaxThreadsPerBlock` 整除。 [cutlass@f3fde583 第 57 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_reduction.hpp#L57)

## sm100_fmha_mla_tma_warpspecialized · `Sm100FmhaMlaKernelTmaWarpspecialized`

<a id="gate-4ff3c9fee7a0048e"></a> `SharedStorageSize` 最大为 `cutlass::arch::sm100_smem_capacity_bytes`。 [cutlass@f3fde583 第 247 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L247)

<a id="gate-dfebcf906a591716"></a> `StagesQK` 必须等于 `StagesPV`。 [cutlass@f3fde583 第 195 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L195)

<a id="gate-6be927caa20619cb"></a> `TileShapeH{}` 必须等于 `128`。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L96)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
