# PORTABLE gemm · 构建器与关联类型（4）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-7645b96621934f"></a> **`AffineRank2RowMajor`**。

<a id="type-7645b96621934f-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L866)

<a id="type-15de0554f5b3d1"></a> **`AffineRankN`**。

<a id="type-15de0554f5b3d1-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L608)

<a id="type-4f1aae5ce0cd18"></a> **`AffineRankN`**。

<a id="type-4f1aae5ce0cd18-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L618)

<a id="type-7ac13fc3e64632"></a> **`AmpereUnpredicatedFprop`**。

<a id="type-7ac13fc3e64632-bdeac9"></a> tile 的表示 `Tiler_K` 在此特化采用 `decltype(min(K{}, _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L65)

<a id="type-7ac13fc3e64632-750afd"></a> tile 的表示 `Tiler_C` 在此特化采用 `decltype(min(C{}, _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L66)

<a id="type-7ac13fc3e64632-866688"></a> tile 的表示 `Tiler_N` 在此特化采用 `_4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L67)

<a id="type-7ac13fc3e64632-e91be6"></a> tile 的表示 `TileM` 在此特化采用 `Tiler_K`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L68)

<a id="type-7ac13fc3e64632-d91129"></a> `TileN` 的形状在该实例绑定为 `Shape<Tiler_N, Z, P, Q>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L69)

<a id="type-7ac13fc3e64632-3a625e"></a> `TileK` 的形状在该实例绑定为 `Shape<Tiler_C,_1,_1,_1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L70)

<a id="type-7ac13fc3e64632-43c527"></a> `TilerFlt` 的形状在该实例绑定为 `Shape<TileM, TileK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L72)

<a id="type-7ac13fc3e64632-31184e"></a> `TilerAct` 的形状在该实例绑定为 `Shape<TileN, TileK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L73)

<a id="type-7ac13fc3e64632-cb3531"></a> `TilerOut` 的形状在该实例绑定为 `Shape<TileM, TileN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L74)

<a id="type-7ac13fc3e64632-cc4fe4"></a> `TileSizeM` 的编译期表示在该实例绑定为 `Int<size(TileM{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L76)

<a id="type-7ac13fc3e64632-1567d5"></a> `TileSizeN` 的编译期表示在该实例绑定为 `Int<size(TileN{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L77)

<a id="type-7ac13fc3e64632-4ce54d"></a> `TileSizeK` 的编译期表示在该实例绑定为 `Int<size(TileK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L78)

<a id="type-7ac13fc3e64632-81d7cf"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_16x8x8_F32TF32TF32F32_TN>, Layout<Shape<_2,_2,_1>>, Tile<_32,_32,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L85)

<a id="type-7ac13fc3e64632-d801bb"></a> 全局内存映射 `GmemLayoutFlt` 在此特化采用 `decltype(make_ordered_layout( Shape< K, Shape< C, T, R, S>>{}, tuple<_4, tuple<_0,_3,_2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L108)

<a id="type-7ac13fc3e64632-f0d3f6"></a> 全局搬运的 tile 映射 `GmemTiledCopyFlt` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, ElementFlt>{}, Layout<Shape <_16, _8>, Stride< _8, _1>>{}, Layout<Shape < _1, _4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L115)

<a id="type-7ac13fc3e64632-492125"></a> 共享内存映射 `SmemLayoutAtomFlt` 在此特化采用 `decltype( composition(Swizzle<1,2,3>{}, Layout<Shape <_8,Shape <_4, _2>>, Stride<_4,Stride<_1,_32>>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L128)

<a id="type-7ac13fc3e64632-30f8c5"></a> 全局搬运的 tile 映射 `GmemTiledCopyAct` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, ElementAct>{}, Layout<Shape <_16, _8>, Stride< _8, _1>>{}, Layout<Shape < _1, _4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L141)

<a id="type-7ac13fc3e64632-77669f"></a> 共享内存映射 `SmemLayoutAtomAct` 在此特化采用 `decltype( composition(Swizzle<1,2,3>{}, Layout<Shape <_8,Shape <_4, _2>>, Stride<_4,Stride<_1,_32>>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L154)

<a id="type-7ac13fc3e64632-2f7105"></a> 全局搬运的 tile 映射 `GmemTiledCopyOut` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<UniversalCopy<uint128_t>, ElementAct>{}, Layout<Shape <_8, _16>, Stride<_1, _8>>{}, Layout<Shape <_4, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L165)

<a id="type-7ac13fc3e64632-a526cd"></a> `SmemLayoutOut` 的坐标映射在该实例绑定为 `Layout<Shape<TileSizeM, TileSizeN>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L174)

<a id="type-0c871262f14d36"></a> **`ApplyFinalReduction`**。

<a id="type-0c871262f14d36-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L91)

<a id="type-0c871262f14d36-9d3923"></a> 张量引用将元素 `ElementVariance` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L93)

<a id="type-0c871262f14d36-27ef71"></a> 张量引用将元素 `ElementMean` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L94)

<a id="type-a1715b97029475"></a> **`ApplyFinalReduction`**。

<a id="type-a1715b97029475-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L91)

<a id="type-a1715b97029475-9d3923"></a> 张量引用将元素 `ElementVariance` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L93)

<a id="type-a1715b97029475-27ef71"></a> 张量引用将元素 `ElementMean` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L94)

<a id="type-25a820d99e7db9"></a> **`ApplyFinalReduction`**。

<a id="type-25a820d99e7db9-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L91)

<a id="type-25a820d99e7db9-9d3923"></a> 张量引用将元素 `ElementVariance` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L93)

<a id="type-25a820d99e7db9-27ef71"></a> 张量引用将元素 `ElementMean` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L94)

<a id="type-e51c8bc60f8c58"></a> **`ApplySoftmax`**。

<a id="type-e51c8bc60f8c58-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L96)

<a id="type-e51c8bc60f8c58-22055a"></a> 张量引用将元素 `ElementD` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L98)

<a id="type-e51c8bc60f8c58-bb87c1"></a> 张量引用将元素 `ElementNorm` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L99)

<a id="type-e51c8bc60f8c58-a5e0a3"></a> 张量引用将元素 `ElementSum` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L100)

<a id="type-e51c8bc60f8c58-bac536"></a> 张量引用将元素 `ElementSoft` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L101)

<a id="type-cdb1f5ec0e4968"></a> **`ApplySoftmax`**。

<a id="type-cdb1f5ec0e4968-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L96)

<a id="type-cdb1f5ec0e4968-22055a"></a> 张量引用将元素 `ElementD` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L98)

<a id="type-cdb1f5ec0e4968-bb87c1"></a> 张量引用将元素 `ElementNorm` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L99)

<a id="type-cdb1f5ec0e4968-a5e0a3"></a> 张量引用将元素 `ElementSum` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L100)

<a id="type-cdb1f5ec0e4968-bac536"></a> 张量引用将元素 `ElementSoft` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L101)

<a id="type-4c1c0978f729c8"></a> **`ArithmeticTupleIterator`**。

<a id="type-4c1c0978f729c8-390ca2"></a> 元素表示 `element_type` 在此特化采用 `ArithTuple`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/arithmetic_tuple.hpp#L186)

<a id="type-84b17d4f986b5e"></a> **`ArithmeticTupleIterator`**。

<a id="type-84b17d4f986b5e-390ca2"></a> 元素表示 `element_type` 在此特化采用 `ArithTuple`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/arithmetic_tuple.hpp#L191)

<a id="type-0844138dc6242d"></a> **`ArithmeticTupleIterator`**。

<a id="type-0844138dc6242d-390ca2"></a> 元素表示 `element_type` 在此特化采用 `ArithTuple`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/arithmetic_tuple.hpp#L151)

<a id="type-126e1a5ca035b4"></a> **`ArrayEngine`**。

<a id="type-126e1a5ca035b4-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L78)

<a id="type-0557165a88128a"></a> **`ArrayEngine`**。

<a id="type-0557165a88128a-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L78)

<a id="type-b7763ced19af5d"></a> **`ArrayEngine`**。

<a id="type-b7763ced19af5d-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L70)

<a id="type-319dbcccfaae21"></a> **`ArrayEngine<sparse_elem<S,T>, N>`**。

<a id="type-319dbcccfaae21-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L99)

<a id="type-adf2075ccc0ab3"></a> **`ArrayEngine<sparse_elem<S,T>, N>`**。

<a id="type-adf2075ccc0ab3-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L99)

<a id="type-b0b908087c5b25"></a> **`ArrayProblemShape`**。

<a id="type-b0b908087c5b25-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/group_array_problem_shape.hpp#L95)

<a id="type-c53349f0edd7c3"></a> **`ArrayProblemShape`**。

<a id="type-c53349f0edd7c3-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/group_array_problem_shape.hpp#L85)

<a id="type-4a8fe4f0baff1f"></a> **`ArrayProblemShape`**。

<a id="type-4a8fe4f0baff1f-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/group_array_problem_shape.hpp#L136)

<a id="type-afc3da1274f39c"></a> **`ArrayProblemShape`**。

<a id="type-afc3da1274f39c-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/group_array_problem_shape.hpp#L136)

<a id="type-4a9f357aca1d04"></a> **`B2bFusedGroupedGemmRun::run`**。

<a id="type-4a9f357aca1d04-6d83f1"></a> 缩放表示 `HostTensorScale` 在此特化采用 `HostTensor<ElementCompute, typename B2bGemm::LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L149)

<a id="type-940dc70492de6b"></a> **`B2bFusedGroupedGemmRun::run`**。

<a id="type-940dc70492de6b-6d83f1"></a> 缩放表示 `HostTensorScale` 在此特化采用 `HostTensor<ElementCompute, typename B2bGemm::LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L149)

<a id="type-b3513d5c112aab"></a> **`B2bGemm`**。

<a id="type-b3513d5c112aab-599cb6"></a> 元素或操作数表示 `ElementA0` 随 `B2bMma::IteratorA0` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L112)

<a id="type-b3513d5c112aab-0699e2"></a> 坐标到存储偏移的映射 `LayoutA0` 随 `B2bMma::IteratorA0` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L113)

<a id="type-b3513d5c112aab-212325"></a> 元素或操作数表示 `ElementB0` 随 `B2bMma::IteratorB0` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L114)

<a id="type-b3513d5c112aab-c8b316"></a> 坐标到存储偏移的映射 `LayoutB0` 随 `B2bMma::IteratorB0` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L115)

<a id="type-b3513d5c112aab-f79b08"></a> 元素或操作数表示 `ElementB1` 随 `B2bMma::IteratorB1` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L116)

<a id="type-b3513d5c112aab-d8e08e"></a> 坐标到存储偏移的映射 `LayoutB1` 随 `B2bMma::IteratorB1` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L117)

<a id="type-b3513d5c112aab-c177c9"></a> 缩放表示 `ScaleBiasData` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L121)

<a id="type-b3513d5c112aab-847514"></a> 矩阵乘加路径 `Mma` 在此特化采用 `B2bMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L146)

<a id="type-496da71ed0a690"></a> **`B2bGemm`**。

<a id="type-496da71ed0a690-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1518)

<a id="type-496da71ed0a690-57d331"></a> 每线程片段类型 `FragmentIteratorAccumulator` 在此特化采用 `epilogue::warp::FragmentIteratorTensorOp< WarpShape, InstructionShape, accum_t, typename Operator::Policy::Operator::FragmentC, layout::RowMajor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1521)

<a id="type-496da71ed0a690-0bca5f"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, SmemIteratorD0, OutputOpNoOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1550)

<a id="type-496da71ed0a690-d50f65"></a> 回写路径 `EpilogueOpApplyLSE` 在此特化采用 `epilogue::thread::ApplyLogSumExp< scalar_t, lse_scalar_t, accum_t, accum_t, 128 / sizeof_bits<scalar_t>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1568)

<a id="type-496da71ed0a690-455d9e"></a> 回写路径 `EpilogueWithLSE` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorLSE, EpilogueOpApplyLSE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1577)

<a id="type-496da71ed0a690-90ea80"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise<16, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1665)

<a id="type-496da71ed0a690-f1fec2"></a> 共享缓冲结构 `AccumulatorSharedStorage` 在此特化采用 `gemm::threadblock::AccumulatorSharedStorage< ThreadblockShape, scalar_t, SmemAccumulatorLayout, MatrixShape<0, 0> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1667)

<a id="type-496da71ed0a690-f1a6bb"></a> 张量引用将元素 `scalar_t` 与实际布局 `SmemAccumulatorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1674)

<a id="type-496da71ed0a690-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1686)

<a id="type-496da71ed0a690-000075"></a> 共享缓冲结构 `AccumulatorSharedStorage` 在此特化采用 `gemm::threadblock::AccumulatorSharedStorage< ThreadblockShape, scalar_t, layout::ColumnMajor, MatrixShape<0, 0> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1849)

<a id="type-309afa48b44686"></a> **`B2bGemm`**。

<a id="type-309afa48b44686-599cb6"></a> 元素或操作数表示 `ElementA0` 随 `B2bMma::IteratorA0` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L112)

<a id="type-309afa48b44686-0699e2"></a> 坐标到存储偏移的映射 `LayoutA0` 随 `B2bMma::IteratorA0` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L113)

<a id="type-309afa48b44686-212325"></a> 元素或操作数表示 `ElementB0` 随 `B2bMma::IteratorB0` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L114)

<a id="type-309afa48b44686-c8b316"></a> 坐标到存储偏移的映射 `LayoutB0` 随 `B2bMma::IteratorB0` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L115)

<a id="type-309afa48b44686-f79b08"></a> 元素或操作数表示 `ElementB1` 随 `B2bMma::IteratorB1` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L116)

<a id="type-309afa48b44686-d8e08e"></a> 坐标到存储偏移的映射 `LayoutB1` 随 `B2bMma::IteratorB1` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L117)

<a id="type-309afa48b44686-c177c9"></a> 缩放表示 `ScaleBiasData` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L121)

<a id="type-309afa48b44686-847514"></a> 矩阵乘加路径 `Mma` 在此特化采用 `B2bMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L146)

<a id="type-270c1ae946dba0"></a> **`B2bGemm`**。

<a id="type-270c1ae946dba0-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L131)

<a id="type-270c1ae946dba0-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L134)

<a id="type-270c1ae946dba0-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L137)

<a id="type-270c1ae946dba0-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L138)

<a id="type-270c1ae946dba0-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L159)

<a id="type-270c1ae946dba0-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L160)

<a id="type-9584339a24a6ee"></a> **`B2bGemm`**。

<a id="type-9584339a24a6ee-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1518)

<a id="type-9584339a24a6ee-57d331"></a> 每线程片段类型 `FragmentIteratorAccumulator` 在此特化采用 `epilogue::warp::FragmentIteratorTensorOp< WarpShape, InstructionShape, accum_t, typename Operator::Policy::Operator::FragmentC, layout::RowMajor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1521)

<a id="type-9584339a24a6ee-0bca5f"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, SmemIteratorD0, OutputOpNoOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1550)

<a id="type-9584339a24a6ee-d50f65"></a> 回写路径 `EpilogueOpApplyLSE` 在此特化采用 `epilogue::thread::ApplyLogSumExp< scalar_t, lse_scalar_t, accum_t, accum_t, 128 / sizeof_bits<scalar_t>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1568)

<a id="type-9584339a24a6ee-455d9e"></a> 回写路径 `EpilogueWithLSE` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorLSE, EpilogueOpApplyLSE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1577)

<a id="type-9584339a24a6ee-90ea80"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise<16, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1665)

<a id="type-9584339a24a6ee-f1fec2"></a> 共享缓冲结构 `AccumulatorSharedStorage` 在此特化采用 `gemm::threadblock::AccumulatorSharedStorage< ThreadblockShape, scalar_t, SmemAccumulatorLayout, MatrixShape<0, 0> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1667)

<a id="type-9584339a24a6ee-f1a6bb"></a> 张量引用将元素 `scalar_t` 与实际布局 `SmemAccumulatorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1674)

<a id="type-9584339a24a6ee-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1686)

<a id="type-9584339a24a6ee-000075"></a> 共享缓冲结构 `AccumulatorSharedStorage` 在此特化采用 `gemm::threadblock::AccumulatorSharedStorage< ThreadblockShape, scalar_t, layout::ColumnMajor, MatrixShape<0, 0> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1849)

<a id="type-c3b7977f401ab8"></a> **`B2bGemm`**。

<a id="type-c3b7977f401ab8-599cb6"></a> 元素或操作数表示 `ElementA0` 随 `B2bMma::IteratorA0` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L112)

<a id="type-c3b7977f401ab8-0699e2"></a> 坐标到存储偏移的映射 `LayoutA0` 随 `B2bMma::IteratorA0` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L113)

<a id="type-c3b7977f401ab8-212325"></a> 元素或操作数表示 `ElementB0` 随 `B2bMma::IteratorB0` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L114)

<a id="type-c3b7977f401ab8-c8b316"></a> 坐标到存储偏移的映射 `LayoutB0` 随 `B2bMma::IteratorB0` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L115)

<a id="type-c3b7977f401ab8-f79b08"></a> 元素或操作数表示 `ElementB1` 随 `B2bMma::IteratorB1` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L116)

<a id="type-c3b7977f401ab8-d8e08e"></a> 坐标到存储偏移的映射 `LayoutB1` 随 `B2bMma::IteratorB1` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L117)

<a id="type-c3b7977f401ab8-c177c9"></a> 缩放表示 `ScaleBiasData` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L121)

<a id="type-c3b7977f401ab8-847514"></a> 矩阵乘加路径 `Mma` 在此特化采用 `B2bMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_gemm.h#L146)

<a id="type-544e8706bfa3c2"></a> **`B2bGemm`**。

<a id="type-544e8706bfa3c2-7b58b9"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1518)

<a id="type-544e8706bfa3c2-57d331"></a> 每线程片段类型 `FragmentIteratorAccumulator` 在此特化采用 `epilogue::warp::FragmentIteratorTensorOp< WarpShape, InstructionShape, accum_t, typename Operator::Policy::Operator::FragmentC, layout::RowMajor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1521)

<a id="type-544e8706bfa3c2-0bca5f"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, SmemIteratorD0, OutputOpNoOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1550)

<a id="type-544e8706bfa3c2-d50f65"></a> 回写路径 `EpilogueOpApplyLSE` 在此特化采用 `epilogue::thread::ApplyLogSumExp< scalar_t, lse_scalar_t, accum_t, accum_t, 128 / sizeof_bits<scalar_t>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1568)

<a id="type-544e8706bfa3c2-455d9e"></a> 回写路径 `EpilogueWithLSE` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorLSE, EpilogueOpApplyLSE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1577)

<a id="type-544e8706bfa3c2-90ea80"></a> 坐标到存储偏移的映射 `SmemAccumulatorLayout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise<16, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1665)

<a id="type-544e8706bfa3c2-f1fec2"></a> 共享缓冲结构 `AccumulatorSharedStorage` 在此特化采用 `gemm::threadblock::AccumulatorSharedStorage< ThreadblockShape, scalar_t, SmemAccumulatorLayout, MatrixShape<0, 0> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1667)

<a id="type-544e8706bfa3c2-f1a6bb"></a> 张量引用将元素 `scalar_t` 与实际布局 `SmemAccumulatorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1674)

<a id="type-544e8706bfa3c2-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1686)

<a id="type-544e8706bfa3c2-000075"></a> 共享缓冲结构 `AccumulatorSharedStorage` 在此特化采用 `gemm::threadblock::AccumulatorSharedStorage< ThreadblockShape, scalar_t, layout::ColumnMajor, MatrixShape<0, 0> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1849)

<a id="type-51ae3e038603fb"></a> **`B2bGemm`**。

<a id="type-51ae3e038603fb-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L131)

<a id="type-51ae3e038603fb-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L134)

<a id="type-51ae3e038603fb-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L137)

<a id="type-51ae3e038603fb-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L138)

<a id="type-51ae3e038603fb-b25483"></a> 元素或操作数表示 `ElementScaleBias` 随 `EpilogueOutputOp0` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L159)

<a id="type-51ae3e038603fb-06e111"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/device/b2b_gemm.h#L160)

<a id="type-b9cc082520d391"></a> **`B2bImplicitGemmConvolution`**。

<a id="type-b9cc082520d391-2dc083"></a> 回写路径 `EpilogueOutputOp0` 随 `B2bMma` 的关联类型 `OutputOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L71)

<a id="type-b9cc082520d391-70ca2a"></a> 回写路径 `EpilogueOutputOp1` 随 `Epilogue` 的关联类型 `OutputOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L72)

<a id="type-b9cc082520d391-a1ef5e"></a> 元素或操作数表示 `ElementScaleBias` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L89)

<a id="type-b9cc082520d391-ee1a32"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L90)

<a id="type-b9cc082520d391-2d1ef3"></a> 矩阵乘加路径 `WarpMmaOperator0` 随 `B2bMma::Policy0` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L92)

<a id="type-b9cc082520d391-6fdeec"></a> 矩阵乘加路径 `WarpMmaOperator1` 随 `B2bMma::Policy1` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L93)

<a id="type-b9cc082520d391-ce8f4c"></a> 所引用的元素和地址布局 `TensorRefA0` 随 `B2bMma::IteratorA0` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L114)

<a id="type-b9cc082520d391-60aa37"></a> 所引用的元素和地址布局 `TensorRefB0` 随 `B2bMma::IteratorB0` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L115)

<a id="type-b9cc082520d391-af65de"></a> 所引用的元素和地址布局 `TensorRefScaleBias0` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L116)

<a id="type-b9cc082520d391-0de434"></a> 所引用的元素和地址布局 `TensorRefB1` 随 `B2bMma::IteratorB1` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L117)

<a id="type-b9cc082520d391-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L118)

<a id="type-20cc54a0f77db9"></a> **`B2bImplicitGemmConvolution`**。

<a id="type-20cc54a0f77db9-2dc083"></a> 回写路径 `EpilogueOutputOp0` 随 `B2bMma` 的关联类型 `OutputOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L71)

<a id="type-20cc54a0f77db9-70ca2a"></a> 回写路径 `EpilogueOutputOp1` 随 `Epilogue` 的关联类型 `OutputOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L72)

<a id="type-20cc54a0f77db9-a1ef5e"></a> 元素或操作数表示 `ElementScaleBias` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L89)

<a id="type-20cc54a0f77db9-ee1a32"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L90)

<a id="type-20cc54a0f77db9-2d1ef3"></a> 矩阵乘加路径 `WarpMmaOperator0` 随 `B2bMma::Policy0` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L92)

<a id="type-20cc54a0f77db9-6fdeec"></a> 矩阵乘加路径 `WarpMmaOperator1` 随 `B2bMma::Policy1` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L93)

<a id="type-20cc54a0f77db9-ce8f4c"></a> 所引用的元素和地址布局 `TensorRefA0` 随 `B2bMma::IteratorA0` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L114)

<a id="type-20cc54a0f77db9-60aa37"></a> 所引用的元素和地址布局 `TensorRefB0` 随 `B2bMma::IteratorB0` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L115)

<a id="type-20cc54a0f77db9-af65de"></a> 所引用的元素和地址布局 `TensorRefScaleBias0` 随 `B2bMma::IteratorAccumulatorScaleBias` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L116)

<a id="type-20cc54a0f77db9-0de434"></a> 所引用的元素和地址布局 `TensorRefB1` 随 `B2bMma::IteratorB1` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L117)

<a id="type-20cc54a0f77db9-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/b2b_implicit_gemm_convolution.h#L118)

<a id="type-68bc51d30e2217"></a> **`B2bImplicitGemmMultistage::copy_tiles_and_advance_0`**。

<a id="type-68bc51d30e2217-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L165)

<a id="type-68bc51d30e2217-906bc7"></a> 每线程片段类型 `WarpLoadedFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L213)

<a id="type-68bc51d30e2217-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L214)

<a id="type-68bc51d30e2217-93e959"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L216)

<a id="type-68bc51d30e2217-f7c7ef"></a> 每线程片段类型 `WarpLoadedFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L217)

<a id="type-68bc51d30e2217-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L219)

<a id="type-68bc51d30e2217-7ffae6"></a> 每线程片段类型 `WarpTransformedFragmentA0` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L220)

<a id="type-68bc51d30e2217-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L221)

<a id="type-68bc51d30e2217-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L222)

<a id="type-68bc51d30e2217-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L223)

<a id="type-54d93bfcbc0ebe"></a> **`B2bImplicitGemmMultistage::copy_tiles_and_advance_0`**。

<a id="type-54d93bfcbc0ebe-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L165)

<a id="type-54d93bfcbc0ebe-906bc7"></a> 每线程片段类型 `WarpLoadedFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L213)

<a id="type-54d93bfcbc0ebe-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L214)

<a id="type-54d93bfcbc0ebe-93e959"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L216)

<a id="type-54d93bfcbc0ebe-f7c7ef"></a> 每线程片段类型 `WarpLoadedFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L217)

<a id="type-54d93bfcbc0ebe-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L219)

<a id="type-54d93bfcbc0ebe-7ffae6"></a> 每线程片段类型 `WarpTransformedFragmentA0` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L220)

<a id="type-54d93bfcbc0ebe-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L221)

<a id="type-54d93bfcbc0ebe-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L222)

<a id="type-54d93bfcbc0ebe-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage.h#L223)

<a id="type-93741b17e4c572"></a> **`B2bImplicitGemmMultistageSmemAccumulator::copy_tiles_and_advance_0`**。

<a id="type-93741b17e4c572-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L168)

<a id="type-93741b17e4c572-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L177)

<a id="type-93741b17e4c572-906bc7"></a> 每线程片段类型 `WarpLoadedFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L223)

<a id="type-93741b17e4c572-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L224)

<a id="type-93741b17e4c572-071602"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L225)

<a id="type-93741b17e4c572-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L226)

<a id="type-93741b17e4c572-7ffae6"></a> 每线程片段类型 `WarpTransformedFragmentA0` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L227)

<a id="type-93741b17e4c572-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L228)

<a id="type-93741b17e4c572-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L229)

<a id="type-93741b17e4c572-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L230)

<a id="type-7fa4fd6ce16749"></a> **`B2bImplicitGemmMultistageSmemAccumulator::copy_tiles_and_advance_0`**。

<a id="type-7fa4fd6ce16749-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L168)

<a id="type-7fa4fd6ce16749-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L177)

<a id="type-7fa4fd6ce16749-906bc7"></a> 每线程片段类型 `WarpLoadedFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L223)

<a id="type-7fa4fd6ce16749-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L224)

<a id="type-7fa4fd6ce16749-071602"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L225)

<a id="type-7fa4fd6ce16749-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L226)

<a id="type-7fa4fd6ce16749-7ffae6"></a> 每线程片段类型 `WarpTransformedFragmentA0` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L227)

<a id="type-7fa4fd6ce16749-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L228)

<a id="type-7fa4fd6ce16749-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L229)

<a id="type-7fa4fd6ce16749-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_multistage_smem_accumulator.h#L230)

<a id="type-d4a043377cd07f"></a> **`B2bImplicitGemmPipelined::operator()`**。

<a id="type-d4a043377cd07f-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L176)

<a id="type-d4a043377cd07f-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L204)

<a id="type-d4a043377cd07f-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L205)

<a id="type-d4a043377cd07f-825ebf"></a> 每线程片段类型 `WarpFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L207)

<a id="type-d4a043377cd07f-ffedba"></a> 每线程片段类型 `WarpFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L209)

<a id="type-d4a043377cd07f-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L211)

<a id="type-c8107c07ef3b13"></a> **`B2bImplicitGemmPipelined::operator()`**。

<a id="type-c8107c07ef3b13-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L176)

<a id="type-c8107c07ef3b13-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L204)

<a id="type-c8107c07ef3b13-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L205)

<a id="type-c8107c07ef3b13-825ebf"></a> 每线程片段类型 `WarpFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L207)

<a id="type-c8107c07ef3b13-ffedba"></a> 每线程片段类型 `WarpFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L209)

<a id="type-c8107c07ef3b13-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined.h#L211)

<a id="type-984d36cb8e5fdc"></a> **`B2bImplicitGemmPipelinedSmemAccumulator::operator()`**。

<a id="type-984d36cb8e5fdc-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L199)

<a id="type-984d36cb8e5fdc-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L209)

<a id="type-984d36cb8e5fdc-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L210)

<a id="type-984d36cb8e5fdc-8ef168"></a> 每线程片段类型 `WarpFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L211)

<a id="type-984d36cb8e5fdc-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L212)

<a id="type-dfb4ed7b588d6b"></a> **`B2bImplicitGemmPipelinedSmemAccumulator::operator()`**。

<a id="type-dfb4ed7b588d6b-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L199)

<a id="type-dfb4ed7b588d6b-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L209)

<a id="type-dfb4ed7b588d6b-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L210)

<a id="type-dfb4ed7b588d6b-8ef168"></a> 每线程片段类型 `WarpFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L211)

<a id="type-dfb4ed7b588d6b-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_implicit_gemm_pipelined_smem_accumulator.h#L212)

<a id="type-47e3dfa3a57e5a"></a> **`B2bMmaBase`**。

<a id="type-47e3dfa3a57e5a-c444a5"></a> `WarpCount0` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape0::kM / WarpGemm0::kM, Shape0::kN / WarpGemm0::kN, Shape0::kK / WarpGemm0::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L93)

<a id="type-47e3dfa3a57e5a-2d6350"></a> `WarpCount1` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape1::kM / WarpGemm1::kM, Shape1::kN / WarpGemm1::kN, Shape1::kK / WarpGemm1::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L96)

<a id="type-2af41f8b70cd4f"></a> **`B2bMmaBase::SharedStorage`**。

<a id="type-2af41f8b70cd4f-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L128)

<a id="type-2af41f8b70cd4f-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base.h#L131)

<a id="type-bb623eb5bf3df4"></a> **`B2bMmaBaseSmemAccumulator::AccumulatorSharedStorage`**。

<a id="type-bb623eb5bf3df4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base_smem_accumulator.h#L111)

<a id="type-d130fbcdeaef9a"></a> **`B2bMmaMultistage::copy_tiles_and_advance_0`**。

<a id="type-d130fbcdeaef9a-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L177)

<a id="type-d130fbcdeaef9a-906bc7"></a> 每线程片段类型 `WarpLoadedFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L241)

<a id="type-d130fbcdeaef9a-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L242)

<a id="type-d130fbcdeaef9a-93e959"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L244)

<a id="type-d130fbcdeaef9a-f7c7ef"></a> 每线程片段类型 `WarpLoadedFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L245)

<a id="type-d130fbcdeaef9a-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L247)

<a id="type-d130fbcdeaef9a-7ffae6"></a> 每线程片段类型 `WarpTransformedFragmentA0` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L248)

<a id="type-d130fbcdeaef9a-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L249)

<a id="type-d130fbcdeaef9a-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L250)

<a id="type-d130fbcdeaef9a-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage.h#L251)

<a id="type-5f4ba6f78beaa4"></a> **`B2bMmaMultistageSmemAccumulator::copy_tiles_and_advance_0`**。

<a id="type-5f4ba6f78beaa4-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L176)

<a id="type-5f4ba6f78beaa4-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L185)

<a id="type-5f4ba6f78beaa4-906bc7"></a> 每线程片段类型 `WarpLoadedFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L247)

<a id="type-5f4ba6f78beaa4-202d97"></a> 每线程片段类型 `WarpLoadedFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L248)

<a id="type-5f4ba6f78beaa4-071602"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L249)

<a id="type-5f4ba6f78beaa4-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L250)

<a id="type-5f4ba6f78beaa4-7ffae6"></a> 每线程片段类型 `WarpTransformedFragmentA0` 随 `Operator0` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L251)

<a id="type-5f4ba6f78beaa4-310f77"></a> 每线程片段类型 `WarpTransformedFragmentB0` 随 `Operator0` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L252)

<a id="type-5f4ba6f78beaa4-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L253)

<a id="type-5f4ba6f78beaa4-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_multistage_smem_accumulator.h#L254)

<a id="type-17e68fc5761525"></a> **`B2bMmaPipelined::operator()`**。

<a id="type-17e68fc5761525-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L179)

<a id="type-17e68fc5761525-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L211)

<a id="type-17e68fc5761525-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L212)

<a id="type-17e68fc5761525-825ebf"></a> 每线程片段类型 `WarpFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L214)

<a id="type-17e68fc5761525-ffedba"></a> 每线程片段类型 `WarpFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L216)

<a id="type-17e68fc5761525-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L218)

<a id="type-8bb6781be0c6af"></a> **`B2bMmaPipelined::operator()`**。

<a id="type-8bb6781be0c6af-2ea64a"></a> 每线程片段类型 `FragmentA1ScaleBias` 随 `IteratorAccumulatorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L179)

<a id="type-8bb6781be0c6af-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L211)

<a id="type-8bb6781be0c6af-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L212)

<a id="type-8bb6781be0c6af-825ebf"></a> 每线程片段类型 `WarpFragmentA1` 随 `FragmentIteratorA1` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L214)

<a id="type-8bb6781be0c6af-ffedba"></a> 每线程片段类型 `WarpFragmentA1ScaleBias` 随 `FragmentIteratorA1ScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L216)

<a id="type-8bb6781be0c6af-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined.h#L218)

<a id="type-b8ed705ed07fa5"></a> **`B2bMmaPipelinedSmemAccumulator::operator()`**。

<a id="type-b8ed705ed07fa5-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L207)

<a id="type-b8ed705ed07fa5-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L217)

<a id="type-b8ed705ed07fa5-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L218)

<a id="type-b8ed705ed07fa5-8ef168"></a> 每线程片段类型 `WarpFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L219)

<a id="type-b8ed705ed07fa5-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L220)

<a id="type-12832d1fb0cae8"></a> **`B2bMmaPipelinedSmemAccumulator::operator()`**。

<a id="type-12832d1fb0cae8-2159e5"></a> 回写路径 `Epilogue0` 在此特化采用 `epilogue::threadblock::EpilogueSmemAccumulator< SmemIteratorD0, FragmentIteratorAccumulator, IteratorAccumulatorScaleBias, OutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L207)

<a id="type-12832d1fb0cae8-3200f3"></a> 每线程片段类型 `WarpFragmentA0` 随 `Operator0` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L217)

<a id="type-12832d1fb0cae8-de7076"></a> 每线程片段类型 `WarpFragmentB0` 随 `Operator0` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L218)

<a id="type-12832d1fb0cae8-8ef168"></a> 每线程片段类型 `WarpFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L219)

<a id="type-12832d1fb0cae8-428508"></a> 每线程片段类型 `WarpFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_pipelined_smem_accumulator.h#L220)

<a id="type-798659244959ac"></a> **`BaseGrouped`**。

<a id="type-798659244959ac-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L73)

<a id="type-798659244959ac-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L79)

<a id="type-798659244959ac-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L85)

<a id="type-798659244959ac-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L86)

<a id="type-798659244959ac-5584d8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `BaseKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L95)

<a id="type-09a694942a2f8d"></a> **`BaseGrouped`**。

<a id="type-09a694942a2f8d-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L73)

<a id="type-09a694942a2f8d-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L79)

<a id="type-09a694942a2f8d-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L85)

<a id="type-09a694942a2f8d-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L86)

<a id="type-09a694942a2f8d-5584d8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `BaseKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L95)

<a id="type-eaafe9e244947a"></a> **`BaseGrouped`**。

<a id="type-eaafe9e244947a-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/base_grouped.h#L73)

<a id="type-eaafe9e244947a-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/base_grouped.h#L79)

<a id="type-eaafe9e244947a-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/base_grouped.h#L85)

<a id="type-eaafe9e244947a-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/base_grouped.h#L86)

<a id="type-eaafe9e244947a-5584d8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `BaseKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/base_grouped.h#L95)

<a id="type-b645df0b329e88"></a> **`BaseGrouped`**。

<a id="type-b645df0b329e88-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/base_grouped.h#L73)

<a id="type-b645df0b329e88-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/base_grouped.h#L79)

<a id="type-b645df0b329e88-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/base_grouped.h#L85)

<a id="type-b645df0b329e88-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/base_grouped.h#L86)

<a id="type-b645df0b329e88-5584d8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `BaseKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/base_grouped.h#L95)

<a id="type-01361156f906c1"></a> **`BlockScaledGemmFunctionalKeyHasher`**。

<a id="type-01361156f906c1-6b5869"></a> 缩放表示 `BlockScaledGemmOperationFunctionalMap` 在此特化采用 `std::unordered_map< BlockScaledGemmFunctionalKey, GemmOperationVectorMap, BlockScaledGemmFunctionalKeyHasher >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/operation_table.h#L424)

<a id="type-5911db84a5c881"></a> **`BlockScaledGemmFunctionalKeyHasher`**。

<a id="type-5911db84a5c881-6b5869"></a> 缩放表示 `BlockScaledGemmOperationFunctionalMap` 在此特化采用 `std::unordered_map< BlockScaledGemmFunctionalKey, GemmOperationVectorMap, BlockScaledGemmFunctionalKeyHasher >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/operation_table.h#L424)

<a id="type-8687b7ce6c644b"></a> **`BlockScaledGemmReferenceOperation::run`**。

<a id="type-8687b7ce6c644b-518da1"></a> 缩放表示 `Sm1xxBlockScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/block_scaled_gemm_reference_operation.h#L240)

<a id="type-829560486e7d32"></a> **`BlockScaledGemmReferenceOperation::run`**。

<a id="type-829560486e7d32-518da1"></a> 缩放表示 `Sm1xxBlockScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/block_scaled_gemm_reference_operation.h#L240)

<a id="type-af228b65c8b9a9"></a> **`BlockScaledGemmReferenceOperation::run`**。

<a id="type-af228b65c8b9a9-39d9dc"></a> 缩放表示 `Sm100BlockScaledConfig` 在此特化采用 `detail::Sm100BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/reference/block_scaled_gemm_reference_operation.h#L246)

<a id="type-4c3ff0fa7aa32c"></a> **`BlockScaledGemmReferenceOperation::run`**。条件 `条件分支 (not is_same_v<ElementSFD, void>)`。

<a id="type-4c3ff0fa7aa32c-7b745b"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig< EpilogueSFVecSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/block_scaled_gemm_reference_operation.h#L270)

<a id="type-c1b5519b5ff16e"></a> **`BlockScaledGemmReferenceOperation::run`**。条件 `条件分支 (not is_same_v<ElementSFD, void>)`。

<a id="type-c1b5519b5ff16e-7b745b"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig< EpilogueSFVecSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/block_scaled_gemm_reference_operation.h#L270)

<a id="type-078623c09adbb1"></a> **`BlockScaledGemmReferenceOperation::run`**。条件 `条件分支 (not is_same_v<ElementSFD, void>)`。

<a id="type-078623c09adbb1-cd894e"></a> 缩放表示 `Sm100BlockScaledOutputConfig` 在此特化采用 `detail::Sm100BlockScaledOutputConfig< EpilogueSFVecSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/reference/block_scaled_gemm_reference_operation.h#L276)

<a id="type-5a202bb89bd44e"></a> **`BlockScaledGemmUniversal3xOperation`**。

<a id="type-5a202bb89bd44e-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/block_scaled_gemm_operation_3x.hpp#L56)

<a id="type-5a202bb89bd44e-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/block_scaled_gemm_operation_3x.hpp#L59)

<a id="type-5a202bb89bd44e-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/block_scaled_gemm_operation_3x.hpp#L79)

<a id="type-5a202bb89bd44e-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/block_scaled_gemm_operation_3x.hpp#L80)

<a id="type-d4e41bdc5ee1a9"></a> **`BlockScaledGemmUniversal3xOperation`**。

<a id="type-d4e41bdc5ee1a9-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/block_scaled_gemm_operation_3x.hpp#L56)

<a id="type-d4e41bdc5ee1a9-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/block_scaled_gemm_operation_3x.hpp#L59)

<a id="type-d4e41bdc5ee1a9-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/block_scaled_gemm_operation_3x.hpp#L79)

<a id="type-d4e41bdc5ee1a9-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/src/block_scaled_gemm_operation_3x.hpp#L80)

<a id="type-fadeaab6f35874"></a> **`BlockScaledGemmUniversal3xOperationBase`**。

<a id="type-fadeaab6f35874-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/block_scaled_gemm_operation_3x.hpp#L58)

<a id="type-fadeaab6f35874-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/block_scaled_gemm_operation_3x.hpp#L61)

<a id="type-fadeaab6f35874-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/block_scaled_gemm_operation_3x.hpp#L81)

<a id="type-fadeaab6f35874-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/block_scaled_gemm_operation_3x.hpp#L82)

<a id="type-7b0b646ff36b0a"></a> **`BlockScaledGemmUniversal3xOperationBase`**。

<a id="type-7b0b646ff36b0a-ca87a6"></a> 元素或操作数表示 `ElementSFA` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/block_scaled_gemm_operation_3x.hpp#L58)

<a id="type-7b0b646ff36b0a-b96f8c"></a> 元素或操作数表示 `ElementSFB` 随 `Operator::CollectiveMainloop` 的关联类型 `ElementSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/block_scaled_gemm_operation_3x.hpp#L61)

<a id="type-7b0b646ff36b0a-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/block_scaled_gemm_operation_3x.hpp#L81)

<a id="type-7b0b646ff36b0a-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/block_scaled_gemm_operation_3x.hpp#L82)

<a id="type-f2a201319e1b09"></a> **`BlockScaledMoeGroupedGemmUniversal3xOperation`**。

<a id="type-f2a201319e1b09-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L1235)

<a id="type-f2a201319e1b09-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/grouped_gemm_operation_3x.hpp#L1236)

<a id="type-8043ec5f537fd4"></a> **`BlockScaledMoeGroupedGemmUniversal3xOperation`**。

<a id="type-8043ec5f537fd4-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L1235)

<a id="type-8043ec5f537fd4-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/grouped_gemm_operation_3x.hpp#L1236)

<a id="type-5fefc042e49697"></a> **`BlockScaledMoeGroupedGemmUniversal3xOperation`**。

<a id="type-5fefc042e49697-870950"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::ElementBlockScaleFactor, void>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L1235)

<a id="type-5fefc042e49697-84344a"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 `conditional_t<epilogue_scalefactor_generation, typename ThreadEpilogueOp::GmemLayoutTagScalefactor, LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/grouped_gemm_operation_3x.hpp#L1236)

<a id="type-fe5a509bb84485"></a> **`BlockScaledSparseGemmUniversal3xOperation`**。

<a id="type-fe5a509bb84485-1755c1"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, typename Base::ElementA, typename Base::LayoutA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/block_scaled_gemm_operation_3x.hpp#L488)

<a id="type-19c9f17f5613c5"></a> **`BlockScaledSparseGemmUniversal3xOperation`**。

<a id="type-19c9f17f5613c5-1755c1"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, typename Base::ElementA, typename Base::LayoutA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/block_scaled_gemm_operation_3x.hpp#L488)

<a id="type-1f82d47b6a2d70"></a> **`BlockwiseGemmFunctionalKeyHasher`**。

<a id="type-1f82d47b6a2d70-759a2b"></a> 运算类型 `BlockwiseGemmOperationFunctionalMap` 在此特化采用 `std::unordered_map< BlockwiseGemmFunctionalKey, GemmOperationVectorMap, BlockwiseGemmFunctionalKeyHasher >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/operation_table.h#L600)

<a id="type-e6ece545d61f93"></a> **`BlockwiseGemmUniversal3xOperation`**。

<a id="type-e6ece545d61f93-ad8517"></a> 元素或操作数表示 `ElementSFA` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/blockwise_gemm_operation_3x.hpp#L56)

<a id="type-e6ece545d61f93-9eac63"></a> 元素或操作数表示 `ElementSFB` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/blockwise_gemm_operation_3x.hpp#L59)

<a id="type-87df65005734cc"></a> **`BlockwiseGemmUniversal3xOperation`**。

<a id="type-87df65005734cc-ad8517"></a> 元素或操作数表示 `ElementSFA` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/blockwise_gemm_operation_3x.hpp#L56)

<a id="type-87df65005734cc-9eac63"></a> 元素或操作数表示 `ElementSFB` 随 `Operator` 的关联类型 `ElementAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/blockwise_gemm_operation_3x.hpp#L59)

<a id="type-2388192243e63c"></a> **`CollectiveSimulation`**。

<a id="type-2388192243e63c-70abe0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized_persistent.cu#L74)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
