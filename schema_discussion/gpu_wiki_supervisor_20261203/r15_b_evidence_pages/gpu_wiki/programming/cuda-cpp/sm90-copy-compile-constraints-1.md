# SM90 copy · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_sm90 · `::copy_stsm`

<a id="gate-d8c740ed058bb2f8"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@e8ecfad7 第 183 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L183)

<a id="gate-bf01366f42f79512"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@71275920 第 183 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm90.hpp#L183)

## copy_sm90 · `::copy_stsm_trans`

<a id="gate-81c3c5c039148788"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@e8ecfad7 第 206 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90.hpp#L206)

<a id="gate-82cc8473f0b0fe87"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@71275920 第 206 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm90.hpp#L206)

## copy_sm90_desc · `::to_CUtensorMapDataType`

<a id="gate-9ced672f8cfb8fa0"></a> 当 `编译分支 (__CUDACC_VER_MAJOR__ >= 12)，编译分支 !defined(__CUDACC_RTC__)` 生效时，`T 的字节数` 必须小于 `0`。 [cutlass@e8ecfad7 第 236 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_desc.hpp#L236)

<a id="gate-6b007d84b027c41e"></a> 当 `编译分支 (__CUDACC_VER_MAJOR__ >= 12)，编译分支 !defined(__CUDACC_RTC__)` 生效时，`T 的字节数` 必须小于 `0`。 [cutlass@71275920 第 236 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/arch/copy_sm90_desc.hpp#L236)

## copy_traits_sm90_im2col · `::make_im2col_tma_copy_desc`

<a id="gate-1b1e8da32f3d12de"></a> `EngineA` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 407 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L407)

<a id="gate-0dc8ebedaa30ff52"></a> `EngineA` 必须满足全局存储条件。 [cutlass@71275920 第 407 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L407)

## copy_traits_sm90_im2col · `::make_tma_atom_im2col`

<a id="gate-40d7af111d6138b6"></a> `product_each(shape(slayout))` 必须等于 `product_each(shape(cta_v_map))`。 [cutlass@e8ecfad7 第 594 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L594)

<a id="gate-90f7886e3f6faf6d"></a> `product_each(shape(slayout))` 必须等于 `product_each(shape(cta_v_map))`。 [cutlass@71275920 第 594 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L594)

<a id="gate-e133315e4380901d"></a> `smem_rank` 最小为 `2`。 [cutlass@e8ecfad7 第 632 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L632)

<a id="gate-8320a4c3813306f3"></a> `smem_rank` 最小为 `2`。 [cutlass@71275920 第 632 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L632)

## copy_traits_sm90_im2col · `::make_tma_copy_im2col`

<a id="gate-cbfd94fc70fc8769"></a> `size(slayout) % cosize(cta_t_map)` 必须等于 `Int<0>{}`。 [cutlass@e8ecfad7 第 740 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L740)

<a id="gate-eb33b52f2b3f9184"></a> `size(slayout) % cosize(cta_t_map)` 必须等于 `Int<0>{}`。 [cutlass@71275920 第 740 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L740)

## copy_traits_sm90_im2col · `Copy_Traits<SM90_TMA_STORE_IM2COL, NumBitsPerTMA, TMATensor>::copy_unpack`

<a id="gate-787a323f5921d386"></a> `TS` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 350 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L350)

<a id="gate-8b5909540af58f74"></a> `TS` 必须满足共享内存条件。 [cutlass@71275920 第 350 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L350)

## copy_traits_sm90_im2col · `TMA_LOAD_IM2COL_Unpack::copy_unpack`

<a id="gate-88504d722b2c94b6"></a> 当 `条件分支 (detail::is_prefetch<CopyOp>)，前项的 else 分支` 生效时，`TD` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L82)

<a id="gate-0c24769d231ebd7f"></a> 当 `条件分支 (detail::is_prefetch<CopyOp>)，前项的 else 分支` 生效时，`TD` 必须满足共享内存条件。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L82)

<a id="gate-e2d7bb46e4ff473d"></a> `src_coord_offset 的秩` 必须等于 `_4{}`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L74)

<a id="gate-30a27aae116b4717"></a> `src_coord_offset 的秩` 必须等于 `_4{}`。 [cutlass@71275920 第 74 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L74)

<a id="gate-8de2ddffb7ab42f4"></a> `rank<1>(src_coord_offset)` 必须等于 `rank<3>(src_coord_offset)`。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_im2col.hpp#L75)

<a id="gate-c94d24c90a4af66d"></a> `rank<1>(src_coord_offset)` 必须等于 `rank<3>(src_coord_offset)`。 [cutlass@71275920 第 75 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_im2col.hpp#L75)

## copy_traits_sm90_multimem · `::get_multimem_ldreduce_copy_atom`

<a id="gate-7388b90a150536b4"></a> 当 `条件分支 (cute::is_same_v<T, cutlass::half_t> && N == 8)，前项的 else 分支，条件分支 (cute::is_same_v<T, cutlass::bfloat16_t> && N == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L142)

## copy_traits_sm90_multimem · `::get_multimem_st_copy_atom`

<a id="gate-504b9b8c5c7cd6a8"></a> 当 `条件分支 (cute::is_same_v<T, cutlass::half_t> && N == 8)，前项的 else 分支，条件分支 (cute::is_same_v<T, cutlass::bfloat16_t> && N == 8)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L158)

## copy_traits_sm90_multimem · `MULTIMEM_LDREDUCE_Unpack::copy_unpack`

<a id="gate-5b6e765fb3fc906d"></a> `TS` 必须满足寄存器存储条件。 [flashinfer@0cb2bc9b 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L57)

<a id="gate-835c5e93cd34ea7f"></a> `size(rD)` 必须等于 `Int<RegNumD>{}`。 [flashinfer@0cb2bc9b 第 65 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L65)

## copy_traits_sm90_multimem · `MULTIMEM_RED_Unpack::copy_unpack`

<a id="gate-be82948e5dd0b9c4"></a> `TS` 必须满足寄存器存储条件。 [flashinfer@0cb2bc9b 第 33 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L33)

<a id="gate-943e526673ff9880"></a> `size(rS)` 必须等于 `Int<RegNumS>{}`。 [flashinfer@0cb2bc9b 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/copy_traits_sm90_multimem.hpp#L41)

## copy_traits_sm90_tma · `::construct_tma_gbasis`

<a id="gate-79e5ce819bce9166"></a> `size(slayout)` 必须等于 `size(cta_v_map)`。 [cutlass@e8ecfad7 第 745 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L745)

<a id="gate-cc95413331d6616d"></a> `size(slayout)` 必须等于 `size(cta_v_map)`。 [hpc-ops@383b07ad 第 744 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L744)

<a id="gate-944da3def6c864e3"></a> `size(slayout)` 必须等于 `size(cta_v_map)`。 [cutlass@147f5673 第 739 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L739)

<a id="gate-11218cfa1d4b3d4e"></a> `size(slayout)` 必须等于 `size(cta_v_map)`。 [cutlass@71275920 第 739 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L739)

<a id="gate-97c7c04e928baef3"></a> `smem_rank` 必须大于 `0`。 [cutlass@e8ecfad7 第 780 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L780)

<a id="gate-7cf0b8f586a833e1"></a> `smem_rank` 必须大于 `0`。 [hpc-ops@383b07ad 第 779 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L779)

<a id="gate-ce7350ecd6a7ca04"></a> `smem_rank` 必须大于 `0`。 [cutlass@147f5673 第 774 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L774)

<a id="gate-5ec817b39ed15bdd"></a> `smem_rank` 必须大于 `0`。 [cutlass@71275920 第 774 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L774)

## copy_traits_sm90_tma · `::fill_tma_gmem_shape_stride`

<a id="gate-e935cf2b98a1e911"></a> `TmaRank` 最小为 `tma_rank`。 [cutlass@e8ecfad7 第 868 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L868)

<a id="gate-9aa8fd494b91b594"></a> `TmaRank` 最小为 `tma_rank`。 [hpc-ops@383b07ad 第 867 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L867)

<a id="gate-3da0e87fac8e501d"></a> `TmaRank` 最小为 `tma_rank`。 [cutlass@147f5673 第 862 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L862)

<a id="gate-36e8287afdaea97b"></a> `TmaRank` 最小为 `tma_rank`。 [cutlass@71275920 第 862 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L862)

<a id="gate-9828bb4207599c76"></a> 以下任选一项：（`uint32_t`、`ShapeT` 必须满足“类型相同”）；（`uint64_t`、`ShapeT` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 864 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L864)

<a id="gate-ac5b37e4b93c823f"></a> 以下任选一项：（`uint32_t`、`ShapeT` 必须满足“类型相同”）；（`uint64_t`、`ShapeT` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 863 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L863)

<a id="gate-f9ca57a6331920a2"></a> 以下任选一项：（`uint32_t`、`ShapeT` 必须满足“类型相同”）；（`uint64_t`、`ShapeT` 必须满足“类型相同”）。 [cutlass@147f5673 第 858 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L858)

<a id="gate-a73847be97f7b221"></a> 以下任选一项：（`uint32_t`、`ShapeT` 必须满足“类型相同”）；（`uint64_t`、`ShapeT` 必须满足“类型相同”）。 [cutlass@71275920 第 858 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L858)

<a id="gate-55d7f9aad7dc3b28"></a> `TmaGmemBasisStride` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 863 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L863)

<a id="gate-371a06cac118e412"></a> `TmaGmemBasisStride` 必须满足元组类型条件。 [hpc-ops@383b07ad 第 862 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L862)

<a id="gate-1c08b5befb712b4c"></a> `TmaGmemBasisStride` 必须满足元组类型条件。 [cutlass@147f5673 第 857 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L857)

<a id="gate-a79abc5cbab20483"></a> `TmaGmemBasisStride` 必须满足元组类型条件。 [cutlass@71275920 第 857 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L857)

## copy_traits_sm90_tma · `::make_tma_copy_atom`

<a id="gate-55d758a6e3a2f70f"></a> `rank_v<decltype(tma_gbasis)>` 必须等于 `2`。 [cutlass@e8ecfad7 第 1157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1157)

## copy_traits_sm90_tma · `::tma_partition`

<a id="gate-c908b859a42a7ccd"></a> `stensor 的 mode 0 长度` 必须等于 `gtensor 的 mode 0 长度`。 [hpc-ops@383b07ad 第 1409 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L1409)

<a id="gate-8f6e074c4b6135ba"></a> `stensor 的 mode 0 长度` 必须等于 `gtensor 的 mode 0 长度`。 [cutlass@147f5673 第 1404 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L1404)

<a id="gate-be319fb5199c14f2"></a> `stensor 的 mode 0 长度` 必须等于 `gtensor 的 mode 0 长度`。 [cutlass@71275920 第 1404 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L1404)

<a id="gate-d758ad289bebaaba"></a> `stensor 的 mode 0 长度` 必须等于 `tensor 的 mode 0 长度`。 [cutlass@e8ecfad7 第 1440 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L1440)

## copy_traits_sm90_tma · `AuxTmaParams`

<a id="gate-7522c20ae2dc084e"></a> `TmaGmemBasis` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 55 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L55)

<a id="gate-ad49c9fdafba1e23"></a> `TmaGmemBasis` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 55 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L55)

<a id="gate-1ac78f4a6b375019"></a> `TmaSwizzle` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 62 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L62)

<a id="gate-4b50e97dfb83fd48"></a> `TmaSwizzle` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 61 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L61)

<a id="gate-d40e108ae03adc70"></a> `TmaSwizzle` 必须满足编译期静态形状或布局条件。 [cutlass@147f5673 第 57 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L57)

<a id="gate-11891973e85e7245"></a> `TmaSwizzle` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 57 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L57)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_G2S, NumBitsPerTMA, OpArgs...>`

<a id="gate-58f06400ff04a24c"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@e8ecfad7 第 551 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L551)

<a id="gate-01ff1068a1ba7f99"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [hpc-ops@383b07ad 第 550 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L550)

<a id="gate-f238cd9b212eacb5"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@147f5673 第 545 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L545)

<a id="gate-97fb4da9b19bd4cc"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@71275920 第 545 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L545)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_G2S, NumBitsPerTMA, OpArgs...>::copy_unpack`

<a id="gate-09cfd23ed980abaf"></a> `TS` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 583 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L583)

<a id="gate-9ea46784bea50d2b"></a> `TS` 必须满足全局存储条件。 [hpc-ops@383b07ad 第 582 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L582)

<a id="gate-a046f9db89343020"></a> `TS` 必须满足全局存储条件。 [cutlass@147f5673 第 577 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L577)

<a id="gate-f4e5f306186f57ed"></a> `TS` 必须满足全局存储条件。 [cutlass@71275920 第 577 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L577)

<a id="gate-8f87778dc053e4b0"></a> `cute::tuple<OpArgs...>`、`cute::tuple<uint64_t*>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 581 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L581)

<a id="gate-11352794bdbd76b8"></a> `cute::tuple<OpArgs...>`、`cute::tuple<uint64_t*>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 580 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L580)

<a id="gate-99904e15c544dc77"></a> `cute::tuple<OpArgs...>`、`cute::tuple<uint64_t*>` 必须满足“类型相同”。 [cutlass@147f5673 第 575 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L575)

<a id="gate-84eea7652f78409a"></a> `cute::tuple<OpArgs...>`、`cute::tuple<uint64_t*>` 必须满足“类型相同”。 [cutlass@71275920 第 575 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L575)

<a id="gate-172e78fe82028326"></a> `TD` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 584 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L584)

<a id="gate-b86dc401269c3611"></a> `TD` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 583 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L583)

<a id="gate-ae520bac36aed147"></a> `TD` 必须满足共享内存条件。 [cutlass@147f5673 第 578 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L578)

<a id="gate-de652de64f891f36"></a> `TD` 必须满足共享内存条件。 [cutlass@71275920 第 578 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L578)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_G2S::PREFETCH, NumBitsPerTMA, Args...>::copy_unpack`

<a id="gate-aea0389900164db4"></a> `TS` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 606 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L606)

<a id="gate-a8e69d32892ff8fd"></a> `TS` 必须满足全局存储条件。 [hpc-ops@383b07ad 第 605 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L605)

<a id="gate-9232ab0bb5d93b1c"></a> `TS` 必须满足全局存储条件。 [cutlass@147f5673 第 600 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L600)

<a id="gate-1b8217e43744724b"></a> `TS` 必须满足全局存储条件。 [cutlass@71275920 第 600 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L600)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_S2G, NumBitsPerTMA>`

<a id="gate-6f3d18dd9677f487"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@e8ecfad7 第 614 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L614)

<a id="gate-df37970433cbbeb1"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [hpc-ops@383b07ad 第 613 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L613)

<a id="gate-81d1cce9109cf870"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@147f5673 第 608 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L608)

<a id="gate-a65ad6c8965779b0"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@71275920 第 608 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L608)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_S2G, NumBitsPerTMA>::copy_unpack`

<a id="gate-7ce8dc5857ec7531"></a> `TD` 必须满足全局存储条件。 [cutlass@e8ecfad7 第 634 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L634)

<a id="gate-8625b72dde228183"></a> `TD` 必须满足全局存储条件。 [hpc-ops@383b07ad 第 633 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L633)

<a id="gate-f2add58564a84dd8"></a> `TD` 必须满足全局存储条件。 [cutlass@147f5673 第 628 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L628)

<a id="gate-245db08ae6edef5e"></a> `TD` 必须满足全局存储条件。 [cutlass@71275920 第 628 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L628)

<a id="gate-33ddd32b322ad179"></a> `TS` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 633 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L633)

<a id="gate-e51219710db2aa27"></a> `TS` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 632 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L632)

<a id="gate-7f29e3a6ceb27eb9"></a> `TS` 必须满足共享内存条件。 [cutlass@147f5673 第 627 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L627)

<a id="gate-45ab099a12094f90"></a> `TS` 必须满足共享内存条件。 [cutlass@71275920 第 627 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L627)

## copy_traits_sm90_tma · `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::copy_unpack`

<a id="gate-52bf3ae928ff1c22"></a> `TS` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 536 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L536)

<a id="gate-61af9ee2d1d7a942"></a> `TS` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 535 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L535)

<a id="gate-883f9a00553468d5"></a> `TS` 必须满足共享内存条件。 [cutlass@147f5673 第 531 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L531)

<a id="gate-ac925ce5b5dd9c27"></a> `TS` 必须满足共享内存条件。 [cutlass@71275920 第 531 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L531)

## copy_traits_sm90_tma · `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::copy_unpack`

<a id="gate-21b08826f129f881"></a> `TS` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L408)

<a id="gate-dc86961d22bc6a7c"></a> `TS` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 407 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L407)

<a id="gate-29156540d637a19e"></a> `TS` 必须满足共享内存条件。 [cutlass@147f5673 第 403 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L403)

<a id="gate-9f08c1f65b242682"></a> `TS` 必须满足共享内存条件。 [cutlass@71275920 第 403 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L403)

## copy_traits_sm90_tma · `Copy_Traits<SM90_TMA_STORE_PTR, NumBitsPerTMA>::copy_unpack`

<a id="gate-11ba35c14b0216b0"></a> `TS` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 449 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L449)

<a id="gate-367d48f5520b699d"></a> `TS` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 448 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L448)

<a id="gate-5ba4ae629ff2b95c"></a> `TS` 必须满足共享内存条件。 [cutlass@147f5673 第 444 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L444)

<a id="gate-8192645b2a307029"></a> `TS` 必须满足共享内存条件。 [cutlass@71275920 第 444 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L444)

## copy_traits_sm90_tma · `TMA_LOAD_Unpack::copy_unpack`

<a id="gate-26b3e57b0ac2ed37"></a> `TD` 必须满足共享内存条件。 [cutlass@e8ecfad7 第 76 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L76)

<a id="gate-63d335287674e8be"></a> `TD` 必须满足共享内存条件。 [hpc-ops@383b07ad 第 75 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L75)

<a id="gate-02db63052b773fcf"></a> `TD` 必须满足共享内存条件。 [cutlass@147f5673 第 71 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L71)

<a id="gate-2e806c9e2db442ea"></a> `TD` 必须满足共享内存条件。 [cutlass@71275920 第 71 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L71)

## copy_traits_sm90_tma_swizzle · `::TMA::SmemSwizzleBase get_tma_swizzle_base`

<a id="gate-5e91a41706146ead"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L82)

<a id="gate-82d4b040899298b0"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L82)

<a id="gate-0602b2396ea5f703"></a> 当 `编译分支 1` 生效时，同时满足：（`4` 最大为 `M`）；（`M` 最大为 `6`）。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L97)

[返回SM90 copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
