# SM90 gemm · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-627df20afcc1804"></a> `sm90_gemm_array_tma_warpspecialized_pingpong`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L130)

<a id="pred-3cdfa8188b8c846"></a> `sm90_gemm_array_tma_warpspecialized_cooperative`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L130)

<a id="pred-6216def771d4595"></a> `sm90_gemm_array_tma_warpspecialized_cooperative`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L130)

<a id="pred-291f3237aee8f6a"></a> `sm90_gemm_array_tma_warpspecialized_cooperative`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L130)

<a id="pred-a4139db9eea8c4e"></a> `sm90_gemm_array_tma_warpspecialized_pingpong`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L130)

<a id="pred-c937e65b14cfbc9"></a> `sm90_gemm_array_tma_warpspecialized_cooperative`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L130)

<a id="pred-0b518a9bd508fde"></a> `sm90_gemm_array_tma_warpspecialized_pingpong`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L130)

<a id="pred-cad149d4d254651"></a> `sm90_gemm_array_tma_warpspecialized_pingpong`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L130)

<a id="pred-c1de7bf5583f1a0"></a> `sm90_gemm_array_tma_warpspecialized_pingpong`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L130)

<a id="pred-f745909b036f01a"></a> `sm90_gemm_array_tma_warpspecialized_cooperative`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 130 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L130)

<a id="pred-334d5e8e3772b83"></a> `sm90_gemm_array_tma_warpspecialized_cooperative`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L129)

<a id="pred-81a7a768f4a55ef"></a> `sm90_gemm_array_tma_warpspecialized_pingpong`。（`TileScheduler_` 必须满足void 类型条件）或（（`IsGroupedGemmKernel` 必须为真）且（编译期类型判定 `is_any_of` 必须对 `TileScheduler_, GroupScheduler` 成立））。 [原特化第 129 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L129)

<a id="pred-abc064b64e0ebb3"></a> `::operator()`。编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支，条件分支 (warp_group_role == WarpGroupRole::Producer)，前项的 else 分支，条件分支 (warp_group_role == WarpGroupRole::Consumer0 || warp_group_role == WarpGroupRole::Consumer1) 生效时，编译期类型判定 `is_any_of` 必须对 `TileScheduler, detail::PersistentTileSchedulerSm90Group<ProblemShape>, detail::PersistentTileSchedulerSm90` 成立。 [原特化第 793 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L793)

<a id="pred-a428f000e8b5ed9"></a> `::operator()`。编译分支 ! defined(__CUDA_ARCH_FEAT_SM90_ALL)，前项的 else 分支，条件分支 (warp_group_role == WarpGroupRole::Producer)，前项的 else 分支，条件分支 (warp_group_role == WarpGroupRole::Consumer0 || warp_group_role == WarpGroupRole::Consumer1) 生效时，编译期类型判定 `is_any_of` 必须对 `TileScheduler, detail::PersistentTileSchedulerSm90Group<ProblemShape>, detail::PersistentTileSchedulerSm90` 成立。 [原特化第 825 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L825)

<a id="pred-cb1a52e318a9ac7"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L148)

<a id="pred-6f181f6df0bf437"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 163 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L163)

<a id="pred-57533d1c0622b23"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L148)

<a id="pred-6bd744ae1b6a788"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 304 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L304)

<a id="pred-398be4c11427b18"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 276 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L276)

<a id="pred-a75182951faa0dd"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 278 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L278)

<a id="pred-c10116e6e68dabd"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 498 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L498)

<a id="pred-f98808cd56c3c91"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 465 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L465)

<a id="pred-1ce685be4742fe9"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 385 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L385)

<a id="pred-6fc97e756931f7c"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 324 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L324)

<a id="pred-6b0869fedaafffa"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 352 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L352)

<a id="pred-fd1133136152bdd"></a> `MakeTensor<SM90::GMMA::sparse_smem_desc<MajorMode>>::operator()`。迭代器须采用所需的稀疏指针表示；实际模板参数 `TEngine`。 [原特化第 118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L118)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-767a0c528)
