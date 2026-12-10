# SM80 attention · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-2cfa5874cf6393"></a> **`::BatchDecodeWithPagedKVCacheKernelMlaCuteSM80`**。条件 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。

<a id="type-2cfa5874cf6393-8aa79d"></a> `LayoutQo` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<HEAD_DIM_CKV>>, Stride<Int<HEAD_DIM_CKV>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L137)

<a id="type-2cfa5874cf6393-e7008c"></a> `LayoutQnope` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<HEAD_DIM_CKV>>, Stride<Int<HEAD_DIM_CKV>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L140)

<a id="type-2cfa5874cf6393-37de3d"></a> `LayoutQpe` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<HEAD_DIM_KPE>>, Stride<Int<HEAD_DIM_KPE>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L142)

<a id="type-2cfa5874cf6393-a73631"></a> `LayoutAtt` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<k_kv_tile_len>>, Stride<Int<k_kv_tile_len + 2>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L145)

<a id="type-2cfa5874cf6393-415c9b"></a> `LayoutOScaleVec` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L148)

<a id="type-2cfa5874cf6393-d1ac17"></a> 坐标到存储偏移的映射 `LayoutSwizzleAtomKV` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, make_layout(make_shape(_8{}, _64{}), make_stride(_64{}, _1{}))))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L150)

<a id="type-2cfa5874cf6393-14adb5"></a> 坐标到存储偏移的映射 `LayoutSwizzleQnope` 在此特化采用 `decltype(tile_to_shape(LayoutSwizzleAtomKV{}, LayoutQnope{}.shape()))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L152)

<a id="type-2cfa5874cf6393-0ce1bd"></a> 坐标到存储偏移的映射 `LayoutSwizzleCkv` 在此特化采用 `decltype(tile_to_shape( LayoutSwizzleAtomKV{}, Shape<Int<k_kv_tile_len>, Int<HEAD_DIM_CKV>, Int<k_smem_stages>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L153)

<a id="type-2cfa5874cf6393-b0338c"></a> 坐标到存储偏移的映射 `LayoutSwizzleQpe` 在此特化采用 `decltype(tile_to_shape(LayoutSwizzleAtomKV{}, LayoutQpe{}.shape()))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L156)

<a id="type-2cfa5874cf6393-3e2972"></a> 坐标到存储偏移的映射 `LayoutSwizzleKpe` 在此特化采用 `decltype(tile_to_shape( LayoutSwizzleAtomKV{}, Shape<Int<k_kv_tile_len>, Int<HEAD_DIM_KPE>, Int<k_smem_stages>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L157)

<a id="type-2cfa5874cf6393-e145b0"></a> 矩阵乘加路径 `TiledMmaAtt` 在此特化采用 `decltype(make_tiled_mma(MMA_Atom<MMA_Traits<SM80_16x8x16_F32F16F16F32_TN>>{}, make_layout(Shape<Int<k_warp_rows>, _1, _1>{}, LayoutRight{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L237)

<a id="type-2cfa5874cf6393-c95ce6"></a> `LayoutOScaleMat` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<HEAD_DIM_CKV>>, Stride<_1, _0>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L281)

<a id="type-2cfa5874cf6393-7e0507"></a> 矩阵乘加路径 `TiledMmaOutput` 在此特化采用 `decltype(make_tiled_mma( MMA_Atom<MMA_Traits<SM80_16x8x8_F32F16F16F32_TN>>{}, make_layout(Shape<Int<k_warp_rows>, Int<k_warp_cols>, _1>{}, LayoutRight{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L286)

<a id="type-82b670d780601a"></a> **`::LaunchSpecForDecodeKernelMlaCuteSM80`**。条件 `编译分支 FLASHINFER_DECODE_CUTE_SM80_CUH_`。

<a id="type-82b670d780601a-8aa79d"></a> `LayoutQo` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<HEAD_DIM_CKV>>, Stride<Int<HEAD_DIM_CKV>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L53)

<a id="type-82b670d780601a-e7008c"></a> `LayoutQnope` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<HEAD_DIM_CKV>>, Stride<Int<HEAD_DIM_CKV>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L56)

<a id="type-82b670d780601a-37de3d"></a> `LayoutQpe` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<HEAD_DIM_KPE>>, Stride<Int<HEAD_DIM_KPE>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L58)

<a id="type-82b670d780601a-a73631"></a> `LayoutAtt` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>, Int<k_kv_tile_len>>, Stride<Int<k_kv_tile_len + 2>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L61)

<a id="type-82b670d780601a-415c9b"></a> `LayoutOScaleVec` 的坐标映射在该实例绑定为 `Layout<Shape<Int<QO_TILE_LEN>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L64)

<a id="type-82b670d780601a-d1ac17"></a> 坐标到存储偏移的映射 `LayoutSwizzleAtomKV` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, make_layout(make_shape(_8{}, _64{}), make_stride(_64{}, _1{}))))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L66)

<a id="type-82b670d780601a-14adb5"></a> 坐标到存储偏移的映射 `LayoutSwizzleQnope` 在此特化采用 `decltype(tile_to_shape(LayoutSwizzleAtomKV{}, LayoutQnope{}.shape()))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L68)

<a id="type-82b670d780601a-0ce1bd"></a> 坐标到存储偏移的映射 `LayoutSwizzleCkv` 在此特化采用 `decltype(tile_to_shape( LayoutSwizzleAtomKV{}, Shape<Int<k_kv_tile_len>, Int<HEAD_DIM_CKV>, Int<k_smem_stages>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L69)

<a id="type-82b670d780601a-b0338c"></a> 坐标到存储偏移的映射 `LayoutSwizzleQpe` 在此特化采用 `decltype(tile_to_shape(LayoutSwizzleAtomKV{}, LayoutQpe{}.shape()))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L71)

<a id="type-82b670d780601a-3e2972"></a> 坐标到存储偏移的映射 `LayoutSwizzleKpe` 在此特化采用 `decltype(tile_to_shape( LayoutSwizzleAtomKV{}, Shape<Int<k_kv_tile_len>, Int<HEAD_DIM_KPE>, Int<k_smem_stages>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode_mla_cute_sm80.cuh#L72)

<a id="type-9cffee6fca0c4f"></a> **`CollectiveMainloopBwdSm80`**。

<a id="type-9cffee6fca0c4f-f4bc14"></a> 矩阵乘加路径 `TiledMmadQ` 在此特化采用 `TiledMMA< MMA_Atom_Arch, AtomLayoutdQ, Tile<Int<16 * CUTE_STATIC_V(size<0>(AtomLayoutdQ{}))>, Int<(MmadQEvenN ? 16 : 8) * CUTE_STATIC_V(size<1>(AtomLayoutdQ{}))>, _16>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L108)

<a id="type-9cffee6fca0c4f-a7f1c2"></a> 共享内存映射 `SmemLayoutAtomQdO` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, kSwizzleBase, kSwizzleBase>{}, Layout<Shape<_8, Int<kBlockKGmem>>, Stride<Int<kBlockKGmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L127)

<a id="type-9cffee6fca0c4f-5d0f78"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQdO{}, make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L131)

<a id="type-9cffee6fca0c4f-e65ef2"></a> 共享内存映射 `SmemLayoutdO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQdO{}, make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages_dO>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L134)

<a id="type-9cffee6fca0c4f-36acad"></a> 共享内存映射 `SmemLayoutAtomKV` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, kSwizzleBase, kSwizzleBase>{}, Layout<Shape<_8, Int<kBlockKGmem>>, Stride<Int<kBlockKGmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L138)

<a id="type-9cffee6fca0c4f-c62bd2"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomKV{}, select<1, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L143)

<a id="type-9cffee6fca0c4f-097fe4"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomKV{}, select<1, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L145)

<a id="type-9cffee6fca0c4f-ff7d4a"></a> 共享内存映射 `SmemLayoutAtomPdS` 在此特化采用 `decltype( composition(Swizzle<kSwizzlePdS, kSwizzleBase, kSwizzleBase>{}, Layout<Shape<Int<kBlockM>, Int<kPBlockN>>, Stride<Int<kPBlockN>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L152)

<a id="type-9cffee6fca0c4f-9df6db"></a> 共享内存映射 `SmemLayoutPdS` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomPdS{}, make_shape(Int<kBlockM>{}, Int<kBlockN>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L156)

<a id="type-9cffee6fca0c4f-36c714"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockM>, Int<kStages>>, Stride<_1, Int<round_up(kBlockM, 64)>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L162)

<a id="type-9cffee6fca0c4f-1237ea"></a> 共享内存映射 `SmemLayoutKt` 在此特化采用 `decltype(composition(SmemLayoutK{}, make_layout(make_shape(get<2>(TileShape_MNK{}), get<1>(TileShape_MNK{})), make_stride(Int<kBlockN>{}, _1{}))))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L178)

<a id="type-9cffee6fca0c4f-65b888"></a> 共享内存映射 `SmemLayoutPdSt` 在此特化采用 `decltype(composition(SmemLayoutPdS{}, make_layout(make_shape(Int<kBlockN>{}, Int<kBlockM>{}), make_stride(Int<kBlockM>{}, _1{}))))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L182)

<a id="type-9cffee6fca0c4f-048839"></a> `R2SLayoutAtomdQaccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<NumMmaThreads>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L188)

<a id="type-9cffee6fca0c4f-c4184b"></a> 拷贝操作或分片 `R2STiledCopydQaccum` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, R2SLayoutAtomdQaccum{}, Layout<Shape < _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L189)

<a id="type-9cffee6fca0c4f-6f8b7d"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumMmaThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L214)

<a id="type-9cffee6fca0c4f-cef77d"></a> 全局搬运的 tile 映射 `GmemTiledCopyQKV` 在此特化采用 `decltype( make_tiled_copy(GmemCopyAtom{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L216)

<a id="type-9cffee6fca0c4f-9c5516"></a> `GmemLayoutAtomLSE` 的坐标映射在该实例绑定为 `Layout<Shape<Int<NumMmaThreads>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L221)

<a id="type-9cffee6fca0c4f-de8c8a"></a> 全局搬运的 tile 映射 `GmemTiledCopyLSE` 在此特化采用 `decltype(make_tiled_copy(GmemCopyAtomLSE{}, GmemLayoutAtomLSE{}, Layout<Shape<_4>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L222)

<a id="type-9cffee6fca0c4f-9838c6"></a> `ShapeQKV` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L227)

<a id="type-9cffee6fca0c4f-310f09"></a> `StrideQKV` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L228)

<a id="type-9cffee6fca0c4f-db24b1"></a> `ShapeLSE` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L229)

<a id="type-9cffee6fca0c4f-2fc37d"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L230)

<a id="type-9cffee6fca0c4f-5f6580"></a> `ShapedQaccum` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L231)

<a id="type-9cffee6fca0c4f-6979a5"></a> `StridedQaccum` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L232)

<a id="type-9cffee6fca0c4f-9de36a"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<Share_QV_Smem, TensorStorageSharedQV, TensorStorageSeparateQV>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm80.hpp#L276)

<a id="type-5433e493b78b63"></a> **`CollectiveMainloopFwdSm80`**。

<a id="type-5433e493b78b63-89bfcc"></a> `TileShape_MNK_PV` 的形状在该实例绑定为 `Shape<decltype(get<0>(TileShape_MNK{})), Int<kHeadDimV>, decltype(get<1>(TileShape_MNK{}))>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L34)

<a id="type-5433e493b78b63-19e4db"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom_Arch, Layout<Shape<Int<kNWarps>,_1,_1>>, Tile<Int<16 * kNWarps>, _16, _16>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L69)

<a id="type-5433e493b78b63-379f02"></a> 共享内存映射 `SmemLayoutAtomQKV` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, kSwizzleBase, kSwizzleBase>{}, Layout<Shape<_8, Int<kBlockKGmem>>, Stride<Int<kBlockKGmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L86)

<a id="type-5433e493b78b63-3e185a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQKV{}, select<0, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L90)

<a id="type-5433e493b78b63-0df1d0"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomQKV{}, make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L92)

<a id="type-5433e493b78b63-55375a"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomQKV{}, make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L96)

<a id="type-5433e493b78b63-b2c754"></a> 共享内存映射 `SmemLayoutVt` 在此特化采用 `decltype( composition(SmemLayoutV{}, make_ordered_layout(make_shape(shape<2>(TileShape_MNK{}), shape<1>(TileShape_MNK{}), Int<kStages>{}), Step<_2, _1, _3>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L99)

<a id="type-5433e493b78b63-6f8b7d"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumMmaThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L117)

<a id="type-5433e493b78b63-cef77d"></a> 全局搬运的 tile 映射 `GmemTiledCopyQKV` 在此特化采用 `decltype( make_tiled_copy(GmemCopyAtom{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L119)

<a id="type-5433e493b78b63-d0de77"></a> `GmemLayoutAtomAppend` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumMmaThreads / kGmemThreadsPerRowAppend>, Int<kGmemThreadsPerRowAppend>>, Stride<Int<kGmemThreadsPerRowAppend>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L136)

<a id="type-5433e493b78b63-cebff4"></a> 全局搬运的 tile 映射 `GmemTiledCopyAppendKV` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtomAppend{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L140)

<a id="type-5433e493b78b63-9838c6"></a> `ShapeQKV` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L145)

<a id="type-5433e493b78b63-ac0aaf"></a> `StrideQK` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L146)

<a id="type-5433e493b78b63-f67bad"></a> 坐标步长 `StrideV` 在此特化采用 `StrideQK`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L147)

<a id="type-5433e493b78b63-df0a01"></a> 坐标步长 `StrideQPacked` 在此特化采用 `std::conditional_t<!PackGQA, StrideQK, Stride<Stride<int64_t, int64_t>, _1, int64_t, int64_t>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L150)

<a id="type-5433e493b78b63-010a80"></a> `ShapePageTable` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L151)

<a id="type-5433e493b78b63-bab2e7"></a> `StridePageTable` 的步幅描述在该实例绑定为 `Stride<int64_t, _1>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L152)

<a id="type-5433e493b78b63-016e8e"></a> `ShapeRotary` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L153)

<a id="type-5433e493b78b63-851a33"></a> `StrideRotary` 的步幅描述在该实例绑定为 `Stride<int64_t, _1>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L154)

<a id="type-5433e493b78b63-03f2e3"></a> `StrideDescale` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L155)

<a id="type-5433e493b78b63-9de36a"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<Share_QV_Smem, TensorStorageSharedQV, TensorStorageSeparateQV>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm80.hpp#L173)

<a id="type-6a723296673535"></a> **`FlashAttnBwdSm80`**。

<a id="type-6a723296673535-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L37)

<a id="type-6a723296673535-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L38)

<a id="type-6a723296673535-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L43)

<a id="type-6a723296673535-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L44)

<a id="type-6a723296673535-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_kernel_sm80.h#L50)

<a id="type-64da829f4dc21d"></a> **`FlashAttnFwdSm80`**。

<a id="type-64da829f4dc21d-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L48)

<a id="type-64da829f4dc21d-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L49)

<a id="type-64da829f4dc21d-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L52)

<a id="type-64da829f4dc21d-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L53)

<a id="type-64da829f4dc21d-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_kernel_sm80.h#L59)

[返回SM80 attention 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-84a9f99af)
