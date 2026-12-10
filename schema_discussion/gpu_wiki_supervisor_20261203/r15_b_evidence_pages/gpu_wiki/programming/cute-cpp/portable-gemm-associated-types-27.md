# PORTABLE gemm · 构建器与关联类型（27）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-2ebb67d133e418"></a> **`iter_e`**。

<a id="type-2ebb67d133e418-348f10"></a> 元素表示 `iter_element` 在此特化采用 `detail::iter_e<T>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer_base.hpp#L69)

<a id="type-2ebb67d133e418-4b6e05"></a> 元素表示 `iter_element_t` 在此特化采用 `typename iter_element<T>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer_base.hpp#L71)

<a id="type-c8fd7f085055fb"></a> **`iterator_traits`**。

<a id="type-c8fd7f085055fb-411cad"></a> 元素表示 `element_type` 在此特化采用 `iter_element_t<Iterator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_base.hpp#L90)

<a id="type-6cba0f7988cbe2"></a> **`iterator_traits`**。

<a id="type-6cba0f7988cbe2-411cad"></a> 元素表示 `element_type` 在此特化采用 `iter_element_t<Iterator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_base.hpp#L90)

<a id="type-c0627b815aebc5"></a> **`iterator_traits`**。

<a id="type-c0627b815aebc5-411cad"></a> 元素表示 `element_type` 在此特化采用 `iter_element_t<Iterator>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer_base.hpp#L90)

<a id="type-d13768af368b0b"></a> **`mx_float4_t`**。

<a id="type-d13768af368b0b-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float_subbyte.h#L490)

<a id="type-7744106123ba98"></a> **`mx_float4_t`**。

<a id="type-7744106123ba98-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float_subbyte.h#L499)

<a id="type-663783179e6ede"></a> **`mx_float6_t`**。

<a id="type-663783179e6ede-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float_subbyte.h#L478)

<a id="type-f15232fd726d97"></a> **`mx_float6_t`**。

<a id="type-f15232fd726d97-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float_subbyte.h#L487)

<a id="type-ef6086f3f92430"></a> **`mx_float8_t`**。

<a id="type-ef6086f3f92430-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float8.h#L1304)

<a id="type-33e001f23ed841"></a> **`mx_float8_t`**。

<a id="type-33e001f23ed841-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float8.h#L1311)

<a id="type-34f163cd5741f0"></a> **`nv_float4_t`**。

<a id="type-34f163cd5741f0-d0445b"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/float_subbyte.h#L502)

<a id="type-aaeb56626cb9fa"></a> **`nv_float4_t`**。

<a id="type-aaeb56626cb9fa-d0445b"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float_subbyte.h#L511)

<a id="type-76dd751c4a8444"></a> **`packed_scale_t`**。

<a id="type-76dd751c4a8444-efe85a"></a> 流水级 `Stage` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L230)

<a id="type-3dfd02d42fdfc3"></a> **`packed_scale_t`**。

<a id="type-3dfd02d42fdfc3-efe85a"></a> 流水级 `Stage` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L238)

<a id="type-d0a880792ad425"></a> **`plus<nvcuda::wmma::fragment<Use, m, n, k, T, Layout>>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-d0a880792ad425-e90d7a"></a> 元素或操作数表示 `ElementType` 随 `Fragment` 的关联类型 `element_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/functional.h#L654)

<a id="type-05f1678a037e48"></a> **`reciprocal_approximate<cutlass::float_ue8m0_t>::plus<nvcuda::wmma::fragment<Use, m, n, k, T, Layout>>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-05f1678a037e48-e90d7a"></a> 元素或操作数表示 `ElementType` 随 `Fragment` 的关联类型 `element_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/functional.h#L1077)

<a id="type-bdeaec60df6d8e"></a> **`reciprocal_approximate<cutlass::float_ue8m0_t>::plus<nvcuda::wmma::fragment<Use, m, n, k, T, Layout>>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-bdeaec60df6d8e-e90d7a"></a> 元素或操作数表示 `ElementType` 随 `Fragment` 的关联类型 `element_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/functional.h#L1074)

<a id="type-545b1975b8054a"></a> **`sparse_ptr`**。

<a id="type-545b1975b8054a-183300"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<Iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_sparse.hpp#L104)

<a id="type-0ab2370d9f06ce"></a> **`subbyte_iterator`**。

<a id="type-0ab2370d9f06ce-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L196)

<a id="type-7a547c36c9c3de"></a> **`subbyte_iterator`**。

<a id="type-7a547c36c9c3de-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L217)

<a id="type-5e175228ff3f72"></a> **`subbyte_iterator`**。

<a id="type-5e175228ff3f72-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L217)

<a id="type-a7d0bf5bde3f1f"></a> **`subbyte_reference`**。

<a id="type-a7d0bf5bde3f1f-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L76)

<a id="type-f2760c29048cfa"></a> **`subbyte_reference`**。

<a id="type-f2760c29048cfa-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L67)

<a id="type-3b972681119bc6"></a> **`subbyte_reference`**。

<a id="type-3b972681119bc6-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L67)

<a id="type-45df22d1935d1f"></a> **`swizzle_ptr`**。

<a id="type-45df22d1935d1f-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_swizzle.hpp#L73)

<a id="type-c17ab52989e4b2"></a> **`swizzle_ptr`**。

<a id="type-c17ab52989e4b2-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer_swizzle.hpp#L75)

<a id="type-2873c6c9ffdd78"></a> **`tensorrt_llm`**。

<a id="type-2873c6c9ffdd78-5889f8"></a> tile 几何 `TileShape` 在此特化采用 `std::tuple<uint32_t, uint32_t, uint32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L147)

<a id="type-ec762985738b93"></a> **`tmem_ptr`**。

<a id="type-ec762985738b93-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer.hpp#L280)

<a id="type-6ab0c2c4466184"></a> **`tmem_ptr`**。

<a id="type-6ab0c2c4466184-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer.hpp#L296)

<a id="type-1a26707dfe1bae"></a> **`tuple_element`**。

<a id="type-1a26707dfe1bae-9c59bc"></a> 元素表示 `tuple_element_t` 在此特化采用 `typename tuple_element<I,T>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/util/type_traits.hpp#L214)

<a id="type-6935b7a3eadce7"></a> **`tuple_element`**。

<a id="type-6935b7a3eadce7-9c59bc"></a> 元素表示 `tuple_element_t` 在此特化采用 `typename tuple_element<I,T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/type_traits.hpp#L259)

<a id="type-debea50a9e2e5b"></a> **`tuple_element`**。

<a id="type-debea50a9e2e5b-9c59bc"></a> 元素表示 `tuple_element_t` 在此特化采用 `typename tuple_element<I,T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/util/type_traits.hpp#L235)

<a id="type-f3942d9387d203"></a> **`use_dq_gemm`**。

<a id="type-f3942d9387d203-34727b"></a> 坐标到存储偏移的映射 `LayoutScaleZero` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cutlass_kernel.h#L53)

<a id="type-a2e395bfcb1760"></a> **`use_dq_gemm<Mma, void_t<typename Mma::IteratorScale>>`**。

<a id="type-a2e395bfcb1760-0fa8da"></a> 坐标到存储偏移的映射 `LayoutScaleZero` 随 `Mma::IteratorScale` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cutlass_kernel.h#L58)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
