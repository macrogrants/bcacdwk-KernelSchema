# PORTABLE primitives · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-8058806d811966"></a> **`::test`**。

<a id="type-8058806d811966-897b9c"></a> 访问器类型与遍历方向 `SampleIterator` 在此特化采用 `SampleIteratorType<SampleItem*>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/algorithms/alg.modifying/alg.random.sample/sample.pass.cpp#L82)

<a id="type-443bde1b353461"></a> **`::test_empty_population`**。

<a id="type-443bde1b353461-897b9c"></a> 访问器类型与遍历方向 `SampleIterator` 在此特化采用 `SampleIteratorType<SampleItem*>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/algorithms/alg.modifying/alg.random.sample/sample.pass.cpp#L109)

<a id="type-68ba20fdba95d1"></a> **`::test_empty_sample`**。

<a id="type-68ba20fdba95d1-897b9c"></a> 访问器类型与遍历方向 `SampleIterator` 在此特化采用 `SampleIteratorType<SampleItem*>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/algorithms/alg.modifying/alg.random.sample/sample.pass.cpp#L125)

<a id="type-96c73dd2978d8f"></a> **`::test_host_device_conversions`**。

<a id="type-96c73dd2978d8f-d45967"></a> 单次访问类型 `HostOrDeviceAccessor` 在此特化采用 `WrapperA<cuda::std::default_accessor<float>>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.relation.fail.cpp#L26)

<a id="type-96c73dd2978d8f-962790"></a> 单次访问类型 `DeviceOrHostAccessor` 在此特化采用 `WrapperB<cuda::std::default_accessor<float>>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.relation.fail.cpp#L27)

<a id="type-e54948946e2594"></a> **`::test_managed_conversions`**。

<a id="type-e54948946e2594-a7a0ca"></a> 单次访问类型 `HostOrDeviceAccessor` 在此特化采用 `Wrapper<cuda::std::default_accessor<float>>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.relation.fail.cpp#L18)

<a id="type-b2c4e8d568266d"></a> **`::test_mdspan_types`**。

<a id="type-b2c4e8d568266d-cdcc02"></a> 元素表示 `element_type` 在此特化采用 `cuda::std::remove_pointer_t<typename A::data_handle_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/properties.pass.cpp#L125)

<a id="type-666e454c433aee"></a> **`::test_mdspan_types`**。

<a id="type-666e454c433aee-cdcc02"></a> 元素表示 `element_type` 在此特化采用 `cuda::std::remove_pointer_t<typename A::data_handle_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/properties.pass.cpp#L127)

<a id="type-60cba1e97902a2"></a> **`::test_mdspan_types`**。

<a id="type-60cba1e97902a2-cdcc02"></a> 元素表示 `element_type` 在此特化采用 `cuda::std::remove_pointer_t<typename A::data_handle_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L70)

<a id="type-ae7d2ac2d6ed18"></a> **`::test_mdspan_types`**。

<a id="type-ae7d2ac2d6ed18-cdcc02"></a> 元素表示 `element_type` 在此特化采用 `cuda::std::remove_pointer_t<typename A::data_handle_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L70)

<a id="type-2600ca7af9b53a"></a> **`::test_small_population`**。

<a id="type-2600ca7af9b53a-897b9c"></a> 访问器类型与遍历方向 `SampleIterator` 在此特化采用 `SampleIteratorType<SampleItem*>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/algorithms/alg.modifying/alg.random.sample/sample.pass.cpp#L142)

<a id="type-afd9bfcb9f09f8"></a> **`::transform_test`**。

<a id="type-afd9bfcb9f09f8-258e9a"></a> 最终 kernel 类型 `TransformKernel` 在此特化采用 `transform::kernel::ConvFilterFormatTransformer<SrcFormat, DstFormat, 4, Element, Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L116)

<a id="type-9df4c25976bc06"></a> **`::transposed`**。条件 `编译分支 _CUDA_STD___LINALG_TRANSPOSED_H`。

<a id="type-9df4c25976bc06-6df979"></a> 元素表示 `__element_type` 在此特化采用 `typename __detail::__transposed_element_accessor<_ElementType, _Accessor>::__element_type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/transposed.h#L301)

<a id="type-ee4f67358c6bb1"></a> **`AffineRank2ColumnMajor`**。

<a id="type-ee4f67358c6bb1-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L748)

<a id="type-55938afb1bae44"></a> **`AffineRank2RowMajor`**。

<a id="type-55938afb1bae44-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L856)

<a id="type-c8ff5c15d98617"></a> **`AffineRankN`**。

<a id="type-c8ff5c15d98617-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L608)

<a id="type-f1440b2b938f32"></a> **`ArithmeticTupleIterator`**。

<a id="type-f1440b2b938f32-390ca2"></a> 元素表示 `element_type` 在此特化采用 `ArithTuple`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/arithmetic_tuple.hpp#L186)

<a id="type-303a0c1b7468ad"></a> **`ArithmeticTupleIterator`**。

<a id="type-303a0c1b7468ad-390ca2"></a> 元素表示 `element_type` 在此特化采用 `ArithTuple`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/numeric/arithmetic_tuple.hpp#L186)

<a id="type-b1e2d9f096afd3"></a> **`ArrayEngine`**。

<a id="type-b1e2d9f096afd3-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L78)

<a id="type-3b088f81405802"></a> **`ArrayEngine<sparse_elem<S,T>, N>`**。

<a id="type-3b088f81405802-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L99)

<a id="type-2d54fded5f4d5a"></a> **`BlockScaledGemmFunctionalKeyHasher`**。

<a id="type-2d54fded5f4d5a-6b5869"></a> 缩放表示 `BlockScaledGemmOperationFunctionalMap` 在此特化采用 `std::unordered_map< BlockScaledGemmFunctionalKey, GemmOperationVectorMap, BlockScaledGemmFunctionalKeyHasher >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/operation_table.h#L424)

<a id="type-a26ac574768521"></a> **`BlockwiseGemmFunctionalKeyHasher`**。

<a id="type-a26ac574768521-759a2b"></a> 运算类型 `BlockwiseGemmOperationFunctionalMap` 在此特化采用 `std::unordered_map< BlockwiseGemmFunctionalKey, GemmOperationVectorMap, BlockwiseGemmFunctionalKeyHasher >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/operation_table.h#L600)

<a id="type-2539b7f62ee56a"></a> **`ColumnMajor`**。

<a id="type-2539b7f62ee56a-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L168)

<a id="type-16e9858b6c1d9b"></a> **`ColumnMajorBlockLinear`**。

<a id="type-16e9858b6c1d9b-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L1011)

<a id="type-ab25a2521561a5"></a> **`ColumnMajorInterleaved`**。

<a id="type-ab25a2521561a5-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L369)

<a id="type-52a705d1322357"></a> **`ConstViewEngine`**。

<a id="type-52a705d1322357-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L124)

<a id="type-7a43fb71d781be"></a> **`ContiguousMatrix`**。

<a id="type-7a43fb71d781be-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L481)

<a id="type-6d823173c8badd"></a> **`ContractionKernel`**。

<a id="type-6d823173c8badd-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L50)

<a id="type-6d823173c8badd-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L51)

<a id="type-6d823173c8badd-ee9f74"></a> 回写路径 `EpilogueThread` 在此特化采用 `epilogue::thread::LinearCombination<ElementC, 1, ElementAccum, ElementScalar>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L52)

<a id="type-6d823173c8badd-61c974"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `epilogue::collective::detail::Sm90TmaWarpSpecializedAdapter<EpilogueOutputOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L118)

<a id="type-6d823173c8badd-c6d46d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveOp` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L119)

<a id="type-d9b9b179e28c9f"></a> **`CublasMMWrapper`**。

<a id="type-d9b9b179e28c9f-aedb52"></a> 坐标到存储偏移的映射 `MatrixLayout` 在此特化采用 `std::tuple<cudaDataType_t, cublasLtOrder_t, uint64_t, uint64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/common/cublasMMWrapper.h#L117)

<a id="type-40f7130d238772"></a> **`CutlassMoeFCRunner`**。

<a id="type-40f7130d238772-3f99a3"></a> 缩放表示 `DeepSeekBlockScaleGemmRunner` 在此特化采用 `tensorrt_llm::kernels::fp8_blockscale_gemm::CutlassFp8BlockScaleGemmRunnerInterface`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L557)

<a id="type-40f7130d238772-c4107e"></a> 缩放表示 `ScaleBiasType` 在此特化采用 `BackBoneType`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_kernels.h#L559)

<a id="type-f193a4751c7bd4"></a> **`Detail`**。

<a id="type-f193a4751c7bd4-7590fd"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `RegularTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L106)

<a id="type-f9ad1ac31ef814"></a> **`ElementOf`**。

<a id="type-f9ad1ac31ef814-607605"></a> 元素表示 `element_type` 在此特化采用 `U`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.assoc.types/readable.traits/indirectly_readable_traits.compile.pass.cpp#L83)

<a id="type-bea1d9fcdeb467"></a> **`EllPredicatedTileAccessIterator`**。

<a id="type-bea1d9fcdeb467-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L977)

<a id="type-bea1d9fcdeb467-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L985)

<a id="type-bea1d9fcdeb467-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L1172)

<a id="type-12f02039ef4a51"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-12f02039ef4a51-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L589)

<a id="type-12f02039ef4a51-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L597)

<a id="type-cc81515cf2c0b1"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE EllPredicatedTileAccessIterator`**。

<a id="type-cc81515cf2c0b1-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L79)

<a id="type-cc81515cf2c0b1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L87)

<a id="type-46c2ec57f03fd0"></a> **`EllPredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-46c2ec57f03fd0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L781)

<a id="type-46c2ec57f03fd0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_access_iterator.h#L789)

<a id="type-7e820a70c36172"></a> **`EllPredicatedTileIterator`**。

<a id="type-7e820a70c36172-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L942)

<a id="type-7e820a70c36172-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L949)

<a id="type-c88f414b9e37fd"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-c88f414b9e37fd-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L486)

<a id="type-c88f414b9e37fd-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L493)

<a id="type-50bbe2f0f4804a"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-50bbe2f0f4804a-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L159)

<a id="type-50bbe2f0f4804a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L166)

<a id="type-50bbe2f0f4804a-7686c0"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `EllPredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L177)

<a id="type-969e2b11f0bfa9"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-969e2b11f0bfa9-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L714)

<a id="type-969e2b11f0bfa9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L721)

<a id="type-6f2d6b6b176623"></a> **`EllPredicatedTileIterator<Shape_, Element_, layout::RowMajorInterleaved<InterleavedK>, AdvanceRank, ThreadMap_, AccessSize>`**。

<a id="type-6f2d6b6b176623-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1144)

<a id="type-6f2d6b6b176623-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_predicated_tile_iterator.h#L1151)

<a id="type-862c49b518ddbe"></a> **`FinalizeTraits<1, TypeExpW_>`**。

<a id="type-862c49b518ddbe-4a558a"></a> 缩放表示 `ScaleTraits` 在此特化采用 `ScaleTraitsStruct<1, TypeExpW_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L773)

<a id="type-862c49b518ddbe-ebc283"></a> 缩放表示 `ScalePackedType` 随 `ScaleTraits` 的关联类型 `PackedType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L774)

<a id="type-862c49b518ddbe-6b7fe6"></a> 缩放表示 `ScaleArrayType` 随 `ScaleTraits` 的关联类型 `ArrayType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L775)

<a id="type-500744d11f2149"></a> **`FinalizeTraits<2, TypeExpW_>`**。

<a id="type-500744d11f2149-fa9f26"></a> 缩放表示 `ScaleTraits` 在此特化采用 `ScaleTraitsStruct<2, TypeExpW_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L782)

<a id="type-500744d11f2149-ebc283"></a> 缩放表示 `ScalePackedType` 随 `ScaleTraits` 的关联类型 `PackedType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L783)

<a id="type-500744d11f2149-6b7fe6"></a> 缩放表示 `ScaleArrayType` 随 `ScaleTraits` 的关联类型 `ArrayType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L784)

<a id="type-4e3289365e7ba4"></a> **`FinalizeTraits<4, TypeExpW_>`**。

<a id="type-4e3289365e7ba4-b74221"></a> 缩放表示 `ScaleTraits` 在此特化采用 `ScaleTraitsStruct<4, TypeExpW_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L791)

<a id="type-4e3289365e7ba4-ebc283"></a> 缩放表示 `ScalePackedType` 随 `ScaleTraits` 的关联类型 `PackedType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L792)

<a id="type-4e3289365e7ba4-6b7fe6"></a> 缩放表示 `ScaleArrayType` 随 `ScaleTraits` 的关联类型 `ArrayType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L793)

<a id="type-72b74e1ba579c2"></a> **`FineGrainedScaleZeroIterator<Shape_, Element_, layout::RowMajor, 0, Alignment_>`**。

<a id="type-72b74e1ba579c2-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/transform/threadblock/fine_grained_scale_zero_iterator.h#L54)

<a id="type-72b74e1ba579c2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/transform/threadblock/fine_grained_scale_zero_iterator.h#L67)

<a id="type-b9de9adf78b361"></a> **`GemmSimt`**。

<a id="type-b9de9adf78b361-b5668a"></a> 访问器类型与遍历方向 `AccumulatorTileIterator` 在此特化采用 `epilogue::warp::TileIteratorSimtCanonical< typename MmaWarp::Shape, typename MmaWarp::ThreadMma, float, layout::RowMajor, typename MmaWarp::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/20_simt_canonical/simt_canonical.cu#L120)

<a id="type-b9de9adf78b361-89f35e"></a> 所引用的元素和地址布局 `TensorRefA` 随 `MmaWarp::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/20_simt_canonical/simt_canonical.cu#L128)

<a id="type-b9de9adf78b361-45fdc1"></a> 所引用的元素和地址布局 `TensorRefB` 随 `MmaWarp::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/20_simt_canonical/simt_canonical.cu#L129)

<a id="type-b9de9adf78b361-3588c5"></a> 所引用的元素和地址布局 `TensorRefC` 随 `AccumulatorTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/20_simt_canonical/simt_canonical.cu#L130)

<a id="type-70e319bf7cdefd"></a> **`GemmTensorOp`**。

<a id="type-70e319bf7cdefd-6003f8"></a> `WarpShape` 的M/N/K 形状在该实例绑定为 `GemmShape< ((Shape::kM + InstructionShape::kM - 1) / InstructionShape::kM) * InstructionShape::kM, ((Shape::kN + InstructionShape::kN - 1) / InstructionShape::kN) * InstructionShape::kN, InstructionShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L89)

<a id="type-70e319bf7cdefd-2bd6b3"></a> 访问器类型与遍历方向 `AccumulatorTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOpCanonical< typename MmaWarp::Shape, InstructionShape, double, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L119)

<a id="type-70e319bf7cdefd-89f35e"></a> 所引用的元素和地址布局 `TensorRefA` 随 `MmaWarp::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L126)

<a id="type-70e319bf7cdefd-45fdc1"></a> 所引用的元素和地址布局 `TensorRefB` 随 `MmaWarp::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L127)

<a id="type-70e319bf7cdefd-3588c5"></a> 所引用的元素和地址布局 `TensorRefC` 随 `AccumulatorTileIterator` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L128)

<a id="type-460d6662c7bbc6"></a> **`GeneralMatrix`**。

<a id="type-460d6662c7bbc6-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L1210)

<a id="type-1709897c84e821"></a> **`GenericBarrier`**。

<a id="type-1709897c84e821-f6441d"></a> 同步对象 `Barrier` 在此特化采用 `GenericBarrier<detail::SyncthreadsSync>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L213)

<a id="type-9ecef8e92363fb"></a> **`GettEpilogueParams`**。

<a id="type-9ecef8e92363fb-094521"></a> 坐标到存储偏移的映射 `LayoutSfD` 随 `TensorSFD` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L214)

<a id="type-e1ddf3feb3d796"></a> **`GettMainloopParams`**。

<a id="type-e1ddf3feb3d796-17cb02"></a> 坐标到存储偏移的映射 `LayoutSfA` 随 `TensorSfA` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L97)

<a id="type-e1ddf3feb3d796-596758"></a> 坐标到存储偏移的映射 `LayoutSfB` 随 `TensorSfB` 的关联类型 `layout_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/gett.hpp#L99)

<a id="type-cf88ee377b23ea"></a> **`GroupedKernel`**。

<a id="type-cf88ee377b23ea-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/grouped.h#L71)

<a id="type-cf88ee377b23ea-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/grouped.h#L77)

<a id="type-cf88ee377b23ea-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/grouped.h#L83)

<a id="type-cf88ee377b23ea-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/grouped.h#L84)

<a id="type-cf88ee377b23ea-5584d8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `BaseKernel::Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/kernel/grouped.h#L93)

<a id="type-454a369d00ed55"></a> **`HasNoexceptIterSwap`**。

<a id="type-454a369d00ed55-ab591c"></a> 元素表示 `element_type` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/predef.iterators/counted.iterator/iter_swap.pass.cpp#L29)

<a id="type-5134637ee9b45c"></a> **`HgemvConfig`**。

<a id="type-5134637ee9b45c-29f130"></a> 矩阵原子类型 `MMA_Atom` 在此特化采用 `MMA_Atom<SM80_16x8x16_F16F16F16F16_TN>`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L29)

<a id="type-5134637ee9b45c-26186a"></a> 矩阵原子类型 `TiledMMA` 在此特化采用 `decltype(make_tiled_mma( MMA_Atom{}, make_layout(Shape<Int<NWarpPerBlock>, _1, _1>{}, GenColMajor{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L30)

<a id="type-11132270421afc"></a> **`HostTensor`**。

<a id="type-11132270421afc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor.h#L90)

<a id="type-85290ca457f794"></a> **`HostTensorPlanarComplex`**。

<a id="type-85290ca457f794-8c47cc"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `TensorRefPlanarComplex<Element, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L90)

<a id="type-85290ca457f794-0361b8"></a> 张量视图 `TensorView` 在此特化采用 `TensorViewPlanarComplex<Element, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L96)

<a id="type-b440c2124e1497"></a> **`HostTensorPlanarComplex`**。

<a id="type-b440c2124e1497-8c47cc"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `TensorRefPlanarComplex<Element, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L90)

<a id="type-b440c2124e1497-0361b8"></a> 张量视图 `TensorView` 在此特化采用 `TensorViewPlanarComplex<Element, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_tensor_planar_complex.h#L96)

<a id="type-8c83583ede5eaa"></a> **`IdentityTensorLayout`**。

<a id="type-8c83583ede5eaa-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref.h#L69)

<a id="type-e37869268fd80e"></a> **`Iterator::get_blocksize`**。

<a id="type-e37869268fd80e-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/ell_iterator.h#L55)

<a id="type-89a6de1d298f44"></a> **`MBarrier`**。条件 `编译分支 !USE_CUSTOM_BARRIER，前项的 else 分支`。

<a id="type-89a6de1d298f44-3c207f"></a> 同步对象 `CtaBarrier` 在此特化采用 `MBarrier<Scope::CTA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L392)

<a id="type-89a6de1d298f44-4db941"></a> 同步对象 `CgaBarrier` 在此特化采用 `MBarrier<Scope::CGA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/barriers.cuh#L393)

<a id="type-502e41396c1b9f"></a> **`MBarrierPair`**。

<a id="type-502e41396c1b9f-39b141"></a> 同步对象 `CtaBarrierPair` 在此特化采用 `MBarrierPair<Scope::CTA, Scope::CTA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L688)

<a id="type-ed75fefffc3987"></a> **`MakeTensor::operator()`**。条件 `条件分支 (has_dereference<Arg0>::value)，前项的 else 分支，条件分支 (sizeof...(Args) == 0 && is_layout<Arg0>::value)`。

<a id="type-ed75fefffc3987-f815e8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `Arg0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L374)

<a id="type-12d5c851b4af7d"></a> **`MakeTensor::operator()`**。条件 `条件分支 (has_dereference<Arg0>::value)，前项的 else 分支，条件分支 (sizeof...(Args) == 0 && is_layout<Arg0>::value)，前项的 else 分支`。

<a id="type-12d5c851b4af7d-a819d6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `decltype(make_layout(arg0, args...))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L379)

<a id="type-131ece5f0c61ff"></a> **`Matrix`**。

<a id="type-131ece5f0c61ff-5fb0d9"></a> 张量引用将元素 `Element` 与实际布局 `kRank` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/thread/matrix.h#L95)

<a id="type-e4f7b5f2e06de9"></a> **`Matrix<Element_, 1, 2>`**。

<a id="type-e4f7b5f2e06de9-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L76)

<a id="type-82a683c03558fe"></a> **`Matrix<Element_, 1, 3>`**。

<a id="type-82a683c03558fe-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L633)

<a id="type-7970b5b6a3a138"></a> **`Matrix<Element_, 1, 4>`**。

<a id="type-7970b5b6a3a138-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L1260)

<a id="type-8aa3703a2330d2"></a> **`Matrix<Element_, 2, 1>`**。

<a id="type-8aa3703a2330d2-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L1939)

<a id="type-4096489a112720"></a> **`Matrix<Element_, 2, 2>`**。

<a id="type-4096489a112720-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L2507)

<a id="type-43dde3bdb7711c"></a> **`Matrix<Element_, 2, 3>`**。

<a id="type-43dde3bdb7711c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L3294)

<a id="type-f9cdb51217b96c"></a> **`Matrix<Element_, 2, 4>`**。

<a id="type-f9cdb51217b96c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L4164)

<a id="type-b90b8c96e3afc8"></a> **`Matrix<Element_, 3, 1>`**。

<a id="type-b90b8c96e3afc8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L5170)

<a id="type-5e1778cb1404db"></a> **`Matrix<Element_, 3, 2>`**。

<a id="type-5e1778cb1404db-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L5818)

<a id="type-c18d4e9082d76d"></a> **`Matrix<Element_, 3, 3>`**。

<a id="type-c18d4e9082d76d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L6703)

<a id="type-e80d8e3c6bdca6"></a> **`Matrix<Element_, 3, 4>`**。

<a id="type-e80d8e3c6bdca6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L7934)

<a id="type-ffb2a95320e128"></a> **`Matrix<Element_, 4, 1>`**。

<a id="type-ffb2a95320e128-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L9246)

[返回PORTABLE primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
