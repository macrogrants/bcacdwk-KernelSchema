# SM90 gemm · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy_sm90 · `::copy_stsm`

<a id="gate-0d3b23c34d351a1c"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 194 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm90.hpp#L194)

<a id="gate-d4c309f87627b336"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@f3fde583 第 183 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm90.hpp#L183)

## copy_sm90 · `::copy_stsm_trans`

<a id="gate-f02d37101df12be1"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cute-gemm@37f3a01e 第 217 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm90.hpp#L217)

<a id="gate-d5793cf02f77fb69"></a> 当 `条件分支 (sizeof(T) == 4)，前项的 else 分支，条件分支 (sizeof(T) == 8)，前项的 else 分支，条件分支 (sizeof(T) == 16)，前项的 else 分支` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `8`）；（`T 的字节数` 必须等于 `16`）。 [cutlass@f3fde583 第 206 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm90.hpp#L206)

## copy_sm90_desc · `::to_CUtensorMapDataType`

<a id="gate-9fd739d810eba92b"></a> 当 `编译分支 (__CUDACC_VER_MAJOR__ >= 12)，编译分支 !defined(__CUDACC_RTC__)，条件分支 (is_same_v<T, int8_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint8_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e4m3_t>)，前项的 else 分支，条件分支 (is_same_v<T, float_e5m2_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint16_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint32_t>)，前项的 else 分支，条件分支 (is_same_v<T, uint64_t>)，前项的 else 分支，条件分支 (is_same_v<T, int32_t>)，前项的 else 分支，条件分支 (is_same_v<T, int64_t>)，前项的 else 分支，条件分支 (is_same_v<T, half_t>)，前项的 else 分支，条件分支 (is_same_v<T, float>)，前项的 else 分支，条件分支 (is_same_v<T, double>)，前项的 else 分支，条件分支 (is_same_v<T, bfloat16_t>)，前项的 else 分支，条件分支 (is_same_v<T, tfloat32_t>)，前项的 else 分支` 生效时，`T 的字节数` 必须小于 `0`。 [cute-gemm@37f3a01e 第 159 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm90_desc.hpp#L159)

<a id="gate-9b464ccba55ea0f0"></a> 当 `编译分支 (__CUDACC_VER_MAJOR__ >= 12)，编译分支 !defined(__CUDACC_RTC__)` 生效时，`T 的字节数` 必须小于 `0`。 [cutlass@f3fde583 第 236 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm90_desc.hpp#L236)

<a id="gate-39eb9d010475b2b8"></a> 当 `编译分支 (__CUDACC_VER_MAJOR__ >= 12)，编译分支 !defined(__CUDACC_RTC__)` 生效时，`T 的字节数` 必须小于 `0`。 [cutlass@df18f5e4 第 236 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm90_desc.hpp#L236)

## copy_traits_sm90_im2col · `::make_im2col_tma_copy_desc`

<a id="gate-ea44ec72719619fa"></a> `EngineA` 必须满足全局存储条件。 [cutlass@f3fde583 第 407 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_im2col.hpp#L407)

<a id="gate-b49824802e5dca90"></a> `EngineA` 必须满足全局存储条件。 [cutlass@df18f5e4 第 407 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L407)

## copy_traits_sm90_im2col · `::make_tma_atom_im2col`

<a id="gate-d6fd4eaf4e3be568"></a> `product_each(shape(slayout))` 必须等于 `product_each(shape(cta_v_map))`。 [cutlass@f3fde583 第 583 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_im2col.hpp#L583)

<a id="gate-df129537bf549b6c"></a> `product_each(shape(slayout))` 必须等于 `product_each(shape(cta_v_map))`。 [cutlass@df18f5e4 第 583 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L583)

<a id="gate-cd1b07430845e2e1"></a> `smem_rank` 最小为 `2`。 [cutlass@f3fde583 第 621 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_im2col.hpp#L621)

<a id="gate-01ff98917ddb55d8"></a> `smem_rank` 最小为 `2`。 [cutlass@df18f5e4 第 621 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L621)

## copy_traits_sm90_im2col · `::make_tma_copy_im2col`

<a id="gate-7b8dc3818ef13559"></a> `size(slayout) % cosize(cta_t_map)` 必须等于 `Int<0>{}`。 [cutlass@f3fde583 第 729 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_im2col.hpp#L729)

<a id="gate-f2303f92fe82fbb9"></a> `size(slayout) % cosize(cta_t_map)` 必须等于 `Int<0>{}`。 [cutlass@df18f5e4 第 729 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L729)

## copy_traits_sm90_im2col · `Copy_Traits<SM90_TMA_STORE_IM2COL, NumBitsPerTMA, TMATensor>::copy_unpack`

<a id="gate-1f6e2d1059089383"></a> `TS` 必须满足共享内存条件。 [cutlass@f3fde583 第 350 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_im2col.hpp#L350)

<a id="gate-8327da786fbeaab0"></a> `TS` 必须满足共享内存条件。 [cutlass@df18f5e4 第 350 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L350)

## copy_traits_sm90_im2col · `TMA_LOAD_IM2COL_Unpack::copy_unpack`

<a id="gate-1591d13ba9eb910c"></a> 当 `条件分支 (detail::is_prefetch<CopyOp>)，前项的 else 分支` 生效时，`TD` 必须满足共享内存条件。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_im2col.hpp#L82)

<a id="gate-47ad86d51f87b924"></a> 当 `条件分支 (detail::is_prefetch<CopyOp>)，前项的 else 分支` 生效时，`TD` 必须满足共享内存条件。 [cutlass@df18f5e4 第 82 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L82)

<a id="gate-184e80ca775e4a5c"></a> `src_coord_offset 的秩` 必须等于 `_4{}`。 [cutlass@f3fde583 第 74 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_im2col.hpp#L74)

<a id="gate-cbf781b3196fcac7"></a> `src_coord_offset 的秩` 必须等于 `_4{}`。 [cutlass@df18f5e4 第 74 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L74)

<a id="gate-9739ab7bda20b5a7"></a> `rank<1>(src_coord_offset)` 必须等于 `rank<3>(src_coord_offset)`。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_im2col.hpp#L75)

<a id="gate-d5990d633c301ffd"></a> `rank<1>(src_coord_offset)` 必须等于 `rank<3>(src_coord_offset)`。 [cutlass@df18f5e4 第 75 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_im2col.hpp#L75)

## copy_traits_sm90_tma · `::construct_tma_gbasis`

<a id="gate-eba0e9c10b288b2b"></a> `product_each(shape(slayout))` 必须等于 `product_each(shape(cta_v_map))`。 [cute-gemm@37f3a01e 第 542 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L542)

<a id="gate-988d457903db5fc8"></a> `size(slayout)` 必须等于 `size(cta_v_map)`。 [cutlass@f3fde583 第 739 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L739)

<a id="gate-067336de7acd51e5"></a> `size(slayout)` 必须等于 `size(cta_v_map)`。 [cutlass@df18f5e4 第 706 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L706)

<a id="gate-d906a78b296358d3"></a> `smem_rank` 必须大于 `0`。 [cute-gemm@37f3a01e 第 577 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L577)

<a id="gate-7576207565734719"></a> `smem_rank` 必须大于 `0`。 [cutlass@f3fde583 第 774 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L774)

<a id="gate-4ee21854fd5cd367"></a> `smem_rank` 必须大于 `0`。 [cutlass@df18f5e4 第 741 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L741)

## copy_traits_sm90_tma · `::fill_tma_gmem_shape_stride`

<a id="gate-0a45909dd5b8ae94"></a> `TmaRank` 最小为 `tma_rank`。 [cute-gemm@37f3a01e 第 665 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L665)

<a id="gate-8ee0d07fb95a6fd2"></a> `TmaRank` 最小为 `tma_rank`。 [cutlass@f3fde583 第 862 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L862)

<a id="gate-6adc6e8b9a9e5286"></a> `TmaRank` 最小为 `tma_rank`。 [cutlass@df18f5e4 第 829 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L829)

<a id="gate-c5b06ebbfbfbda0e"></a> 以下任选一项：（`uint32_t`、`ShapeT` 必须满足“类型相同”）；（`uint64_t`、`ShapeT` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 661 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L661)

<a id="gate-aefa5129dace2f75"></a> 以下任选一项：（`uint32_t`、`ShapeT` 必须满足“类型相同”）；（`uint64_t`、`ShapeT` 必须满足“类型相同”）。 [cutlass@f3fde583 第 858 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L858)

<a id="gate-9ef0b756c5735b18"></a> 以下任选一项：（`uint32_t`、`ShapeT` 必须满足“类型相同”）；（`uint64_t`、`ShapeT` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 825 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L825)

<a id="gate-4d0bffb835cd9368"></a> `TmaGmemBasisStride` 必须满足元组类型条件。 [cute-gemm@37f3a01e 第 660 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L660)

<a id="gate-577f19ac19259174"></a> `TmaGmemBasisStride` 必须满足元组类型条件。 [cutlass@f3fde583 第 857 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L857)

<a id="gate-9cccea80d0f5d4eb"></a> `TmaGmemBasisStride` 必须满足元组类型条件。 [cutlass@df18f5e4 第 824 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L824)

## copy_traits_sm90_tma · `::tma_partition`

<a id="gate-e82a01d282963148"></a> `stensor 的 mode 0 长度` 必须等于 `gtensor 的 mode 0 长度`。 [cutlass@f3fde583 第 1393 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L1393)

<a id="gate-4b941509e100f259"></a> `stensor 的 mode 0 长度` 必须等于 `gtensor 的 mode 0 长度`。 [cutlass@df18f5e4 第 1360 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L1360)

## copy_traits_sm90_tma · `AuxTmaParams`

<a id="gate-7106e34deb2cde65"></a> `TmaGmemBasis` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 51 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L51)

<a id="gate-5aaa29f72c43346b"></a> `TmaGmemBasis` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 55 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L55)

<a id="gate-5a59ff525538a660"></a> `TmaGmemBasis` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 55 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L55)

<a id="gate-e4235eb24b30f209"></a> `TmaSwizzle` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 53 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L53)

<a id="gate-d9f821d0306ec2cf"></a> `TmaSwizzle` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 57 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L57)

<a id="gate-b750b9daa783bdf3"></a> `TmaSwizzle` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 57 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L57)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_G2S, NumBitsPerTMA, OpArgs...>`

<a id="gate-c649d8454175dcee"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cute-gemm@37f3a01e 第 371 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L371)

<a id="gate-7760eab3e36f8eda"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@f3fde583 第 545 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L545)

<a id="gate-ea2c04d91d245a4b"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@df18f5e4 第 512 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L512)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_G2S, NumBitsPerTMA, OpArgs...>::copy_unpack`

<a id="gate-fd58bfe83f6c3447"></a> `TS` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 396 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L396)

<a id="gate-7dc95e5ca6aa7a5f"></a> `TS` 必须满足全局存储条件。 [cutlass@f3fde583 第 577 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L577)

<a id="gate-1052c78a8f5455eb"></a> `TS` 必须满足全局存储条件。 [cutlass@df18f5e4 第 544 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L544)

<a id="gate-9849d1e4dc02287d"></a> `cute::tuple<OpArgs...>`、`cute::tuple<uint64_t*>` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 394 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L394)

<a id="gate-90e754e2ab5464dc"></a> `cute::tuple<OpArgs...>`、`cute::tuple<uint64_t*>` 必须满足“类型相同”。 [cutlass@f3fde583 第 575 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L575)

<a id="gate-365f74411acc0c37"></a> `cute::tuple<OpArgs...>`、`cute::tuple<uint64_t*>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 542 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L542)

<a id="gate-103cd88e4878926e"></a> `TD` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 397 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L397)

<a id="gate-c03710421773a0aa"></a> `TD` 必须满足共享内存条件。 [cutlass@f3fde583 第 578 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L578)

<a id="gate-d36754a77beff36b"></a> `TD` 必须满足共享内存条件。 [cutlass@df18f5e4 第 545 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L545)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_G2S::PREFETCH, NumBitsPerTMA, Args...>::copy_unpack`

<a id="gate-f220d75450042146"></a> `TS` 必须满足全局存储条件。 [cutlass@f3fde583 第 600 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L600)

<a id="gate-5aca7476ac452567"></a> `TS` 必须满足全局存储条件。 [cutlass@df18f5e4 第 567 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L567)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_S2G, NumBitsPerTMA>`

<a id="gate-e98d25c7a732ec1b"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cute-gemm@37f3a01e 第 413 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L413)

<a id="gate-464223479904e6e2"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@f3fde583 第 608 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L608)

<a id="gate-59c21a8ed591510a"></a> `int32_t(NumBitsPerTMA::value / 8)` 可被 `16` 整除。 [cutlass@df18f5e4 第 575 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L575)

## copy_traits_sm90_tma · `Copy_Traits<SM90_BULK_COPY_S2G, NumBitsPerTMA>::copy_unpack`

<a id="gate-ee6104cb69601a8d"></a> `TD` 必须满足全局存储条件。 [cute-gemm@37f3a01e 第 433 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L433)

<a id="gate-ad53b6f65ae888b0"></a> `TD` 必须满足全局存储条件。 [cutlass@f3fde583 第 628 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L628)

<a id="gate-fd7071875292b037"></a> `TD` 必须满足全局存储条件。 [cutlass@df18f5e4 第 595 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L595)

<a id="gate-5e4fb5decfd83177"></a> `TS` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 432 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L432)

<a id="gate-e73b0fb6f0411189"></a> `TS` 必须满足共享内存条件。 [cutlass@f3fde583 第 627 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L627)

<a id="gate-31c446e25fb9ae83"></a> `TS` 必须满足共享内存条件。 [cutlass@df18f5e4 第 594 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L594)

## copy_traits_sm90_tma · `Copy_Traits<SM90_TMA_LOAD_MULTICAST_OP, NumBitsPerTMA>::copy_unpack`

<a id="gate-6f0add8aac87320a"></a> `TD` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 226 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L226)

## copy_traits_sm90_tma · `Copy_Traits<SM90_TMA_LOAD_OP, NumBitsPerTMA>::copy_unpack`

<a id="gate-853e1fa8d8ebe3d2"></a> `TD` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 109 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L109)

## copy_traits_sm90_tma · `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::copy_unpack`

<a id="gate-0d892415814e7df9"></a> `TS` 必须满足共享内存条件。 [cutlass@f3fde583 第 531 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L531)

<a id="gate-bd1431aec6439ae5"></a> `TS` 必须满足共享内存条件。 [cutlass@df18f5e4 第 498 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L498)

## copy_traits_sm90_tma · `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::copy_unpack`

<a id="gate-cbddfdd3f5a93fd2"></a> `TS` 必须满足共享内存条件。 [cute-gemm@37f3a01e 第 357 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L357)

<a id="gate-18c93126889d5a57"></a> `TS` 必须满足共享内存条件。 [cutlass@f3fde583 第 403 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L403)

<a id="gate-cc5f8a8c56269de0"></a> `TS` 必须满足共享内存条件。 [cutlass@df18f5e4 第 370 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L370)

## copy_traits_sm90_tma · `Copy_Traits<SM90_TMA_STORE_PTR, NumBitsPerTMA>::copy_unpack`

<a id="gate-142e2fdb63cdd053"></a> `TS` 必须满足共享内存条件。 [cutlass@f3fde583 第 444 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L444)

<a id="gate-68be9a60c277b76a"></a> `TS` 必须满足共享内存条件。 [cutlass@df18f5e4 第 411 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L411)

## copy_traits_sm90_tma · `TMA_LOAD_Unpack::copy_unpack`

<a id="gate-2102237a888c1ed0"></a> `TD` 必须满足共享内存条件。 [cutlass@f3fde583 第 71 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma.hpp#L71)

<a id="gate-e2dd4eb751e72ef1"></a> `TD` 必须满足共享内存条件。 [cutlass@df18f5e4 第 71 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma.hpp#L71)

## copy_traits_sm90_tma_swizzle · `::TMA::SmemSwizzleBase get_tma_swizzle_base`

<a id="gate-e4d2ab851d5c3ef2"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@f3fde583 第 82 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L82)

<a id="gate-c8f6061405540ada"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@df18f5e4 第 84 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L84)

<a id="gate-28b13abe59425893"></a> 当 `编译分支 1` 生效时，同时满足：（`4` 最大为 `M`）；（`M` 最大为 `6`）。 [cutlass@f3fde583 第 97 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L97)

<a id="gate-ccf171464a694461"></a> 当 `编译分支 1` 生效时，同时满足：（`4` 最大为 `M`）；（`M` 最大为 `6`）。 [cutlass@df18f5e4 第 99 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L99)

<a id="gate-427ee26a207964a5"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@f3fde583 第 88 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L88)

<a id="gate-fd20af5630607b57"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支，条件分支 (M == 6)` 生效时，`B` 必须等于 `2`。 [cutlass@f3fde583 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L92)

<a id="gate-93572a91615dddfe"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`B` 必须等于 `2`。 [cutlass@df18f5e4 第 90 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L90)

<a id="gate-ec8845fcab5fb711"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)，前项的 else 分支，条件分支 (M == 6)` 生效时，`B` 必须等于 `2`。 [cutlass@df18f5e4 第 94 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L94)

<a id="gate-159d693188ea7698"></a> 当 `编译分支 1，前项的 else 分支` 生效时，`M` 必须等于 `4`。 [cutlass@f3fde583 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L102)

<a id="gate-6ff57ce68e7a8135"></a> 当 `编译分支 1，前项的 else 分支` 生效时，`M` 必须等于 `4`。 [cutlass@df18f5e4 第 104 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L104)

<a id="gate-37373d32ba688a6e"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@f3fde583 第 89 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L89)

<a id="gate-3ade709ad14e72b4"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5)` 生效时，`S` 必须等于 `2`。 [cutlass@df18f5e4 第 91 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L91)

<a id="gate-8c0e7328f84f9510"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L83)

<a id="gate-8fcf6d3e777ac0f1"></a> 当 `条件分支 (M == 4)` 生效时，`S` 必须等于 `3`。 [cutlass@df18f5e4 第 85 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L85)

## copy_traits_sm90_tma_swizzle · `::TMA::SmemSwizzleBits get_tma_swizzle_bits`

<a id="gate-0d0e68e644c52438"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cute-gemm@37f3a01e 第 52 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L52)

<a id="gate-86d0a82b6554adfb"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@f3fde583 第 51 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L51)

<a id="gate-af9f2b134a8a7759"></a> 当 `条件分支 (M == 4)` 生效时，同时满足：（`0` 最大为 `B`）；（`B` 最大为 `3`）。 [cutlass@df18f5e4 第 52 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L52)

<a id="gate-d266b02437ee1dd1"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5 &#124;&#124; M == 6)` 生效时，`B` 必须等于 `2`。 [cutlass@f3fde583 第 59 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L59)

<a id="gate-59cd8083726efb68"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5 &#124;&#124; M == 6)` 生效时，`B` 必须等于 `2`。 [cutlass@df18f5e4 第 61 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L61)

<a id="gate-91d9a3e8bac8cead"></a> 当 `条件分支 (M == 4)，前项的 else 分支` 生效时，`M` 必须小于 `0`。 [cute-gemm@37f3a01e 第 60 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L60)

<a id="gate-3e8c85598fddfe82"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5 &#124;&#124; M == 6)，前项的 else 分支` 生效时，`M` 必须小于 `0`。 [cutlass@f3fde583 第 65 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L65)

<a id="gate-adaf300873a32c93"></a> 当 `条件分支 (M == 4)，前项的 else 分支，条件分支 (M == 5 &#124;&#124; M == 6)，前项的 else 分支` 生效时，`M` 必须小于 `0`。 [cutlass@df18f5e4 第 67 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_traits_sm90_tma_swizzle.hpp#L67)

## fpA_intB_launcher_sm90 · `::sm90_generic_mixed_gemm_kernelLauncher`

<a id="gate-f62488571d64e792"></a> 当 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)` 生效时，以下任选一项：（`CutlassActivationType`、`cutlass::float_e4m3_t` 必须不满足“类型相同”）；（`CutlassScaleZeroType`、`cutlass::half_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L89)

<a id="gate-b86f0a972aa518a1"></a> 当 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)` 生效时，以下任选一项：（`CutlassActivationType`、`cutlass::half_t` 必须满足“类型相同”）；（`CutlassActivationType`、`cutlass::bfloat16_t` 必须满足“类型相同”）；（`CutlassActivationType`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`CutlassActivationType`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L77)

<a id="gate-f17832259165cdbd"></a> 当 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)` 生效时，以下任选一项：（`CutlassWeightType`、`uint8_t` 必须满足“类型相同”）；（`CutlassWeightType`、`cutlass::uint4b_t` 必须满足“类型相同”）；（`CutlassWeightType`、`cutlass::float_e4m3_t` 必须满足“类型相同”）；（`CutlassWeightType`、`cutlass::float_e5m2_t` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 83 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L83)

<a id="gate-a235d82978ec5f83"></a> 当 `编译分支 COMPILE_HOPPER_TMA_GEMMS，条件分支 (!should_filter_tma_warp_specialized_gemm_problem_shape_v< cutlass::arch::Sm90, CTAShape, ClusterShape, false, ActivationType>)` 生效时，`EpilogueTag`、`tensorrt_llm::cutlass_extensions::EpilogueOpBias` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/launchers/fpA_intB_launcher_sm90.inl#L132)

## mma_sm90 · `::constexpr`

<a id="gate-3f160f43a337232f"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 686 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L686)

<a id="gate-4d13dd69007219ce"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 841 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L841)

<a id="gate-c594cb592a70e753"></a> `MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 996 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L996)

<a id="gate-fdabfc8785e79de2"></a> 当 `条件分支 (is_same_v<ElementA, int8_t> && is_same_v<ElementB, int8_t>)` 生效时，`MajorA` 必须等于 `GMMA::Major::K`。 [cutlass@f3fde583 第 2248 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm90.hpp#L2248)

[返回SM90 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
