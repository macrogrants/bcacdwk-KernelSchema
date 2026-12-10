# SM100 gemm · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-6a99eb218de5215"></a> `sm100_gemm_array_tma_warpspecialized`。`SchedulerPipelineStageCount % (IsTensorMapUpdateAsync ? NumTensorMapUpdaterThreads / NumThreadsPerWarp : 1)` 取值等于 `0`。 [原特化第 160 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L160)

<a id="pred-15f9d23ddc3eb09"></a> `sm100_gemm_array_tma_warpspecialized`。`SchedulerPipelineStageCount % (IsTensorMapUpdateAsync ? NumTensorMapUpdaterThreads / NumThreadsPerWarp : 1)` 取值等于 `0`。 [原特化第 160 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L160)

<a id="pred-e41fc0c01867af7"></a> `sm100_gemm_array_tma_warpspecialized`。`SchedulerPipelineStageCount % (IsTensorMapUpdateAsync ? NumTensorMapUpdaterThreads / NumThreadsPerWarp : 1)` 取值等于 `0`。 [原特化第 160 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L160)

<a id="pred-9ce102512261182"></a> `sm100_gemm_array_tma_warpspecialized`。`SchedulerPipelineStageCount % (IsTensorMapUpdateAsync ? NumTensorMapUpdaterThreads / NumThreadsPerWarp : 1)` 取值等于 `0`。 [原特化第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L160)

<a id="pred-2afa6aea6590528"></a> `sm100_gemm_array_tma_warpspecialized`。`SchedulerPipelineStageCount % (IsTensorMapUpdateAsync ? NumTensorMapUpdaterThreads / NumThreadsPerWarp : 1)` 取值等于 `0`。 [原特化第 160 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L160)

<a id="pred-20ac33dbb6285eb"></a> `sm100_gemm_array_tma_warpspecialized`。`SchedulerPipelineStageCount % (IsTensorMapUpdateAsync ? NumTensorMapUpdaterThreads / NumThreadsPerWarp : 1)` 取值等于 `0`。 [原特化第 160 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L160)

<a id="pred-dfeb54535b2385e"></a> `mma_traits_sm100`。（（（`VS` 取值等于 `64`）且（（（`a_type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）或（`a_type`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））且（（`b_type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）或（`b_type`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））））且（`sf_type`、`cutlass::float_ue8m0_t` 必须满足“类型相同”））或（`VS` 取值等于 `32`）。 [原特化第 3580 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3580)

<a id="pred-b647f013ad6d605"></a> `mma_traits_sm100`。（（（`VS` 取值等于 `64`）且（（（`a_type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）或（`a_type`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））且（（`b_type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）或（`b_type`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））））且（`sf_type`、`cutlass::float_ue8m0_t` 必须满足“类型相同”））或（`VS` 取值等于 `32`）。 [原特化第 3774 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3774)

<a id="pred-a18858bfc320e66"></a> `Copy_Traits<SM100_TMA_2SM_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 106 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100_tma.hpp#L106)

<a id="pred-a512bbd0993080f"></a> `Copy_Traits<SM100_TMA_2SM_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 106 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_tma.hpp#L106)

<a id="pred-18a4a590345a225"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 194 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm100_tma.hpp#L194)

<a id="pred-32355aeb9bb5493"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 201 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm100_tma.hpp#L201)

<a id="pred-f28e8b58a545f7c"></a> `MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`。（（（`VS` 取值等于 `32`）且（（（`a_type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）或（`a_type`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））且（（`b_type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）或（`b_type`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））））且（`sf_type`、`cutlass::float_ue8m0_t` 必须满足“类型相同”））或（`VS` 取值等于 `16`）。 [原特化第 3486 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3486)

<a id="pred-7efe105d0ec631f"></a> `MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`。（（（`VS` 取值等于 `32`）且（（（`a_type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）或（`a_type`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））且（（`b_type`、`cutlass::float_e2m1_t` 必须满足“类型相同”）或（`b_type`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））））且（`sf_type`、`cutlass::float_ue8m0_t` 必须满足“类型相同”））或（`VS` 取值等于 `16`）。 [原特化第 2549 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2549)

<a id="pred-1e3e0aa81e8ca45"></a> `MakeTensor<UMMA::sparse_smem_desc<MajorMode>>::operator()`。迭代器须采用所需的稀疏指针表示；实际模板参数 `TEngine`。 [原特化第 392 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L392)

<a id="pred-76438445ade8368"></a> `MakeTensor<UMMA::sparse_smem_desc<MajorMode>>::operator()`。迭代器须采用所需的稀疏指针表示；实际模板参数 `TEngine`。 [原特化第 362 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L362)

[返回SM100 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-b41b573db)
