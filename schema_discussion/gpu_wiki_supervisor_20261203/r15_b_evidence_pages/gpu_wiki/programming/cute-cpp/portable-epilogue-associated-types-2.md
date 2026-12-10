# PORTABLE epilogue · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bfaaf2e47e3f5c"></a> **`DefaultEpilogueComplexTensorOpBlas3`**。

<a id="type-bfaaf2e47e3f5c-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L115)

<a id="type-bfaaf2e47e3f5c-879b27"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput , kBlasMode >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L123)

<a id="type-bfaaf2e47e3f5c-ff030a"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< typename WarpMmaTensorOp::Shape, typename WarpMmaTensorOp::Policy::Operator::Shape, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L137)

<a id="type-bfaaf2e47e3f5c-5ba697"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput, kBlasMode >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L213)

<a id="type-ad6b15176d7d8a"></a> **`DefaultEpilogueComplexTensorOpBlas3`**。

<a id="type-ad6b15176d7d8a-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L115)

<a id="type-ad6b15176d7d8a-879b27"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput , kBlasMode >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L123)

<a id="type-ad6b15176d7d8a-ff030a"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< typename WarpMmaTensorOp::Shape, typename WarpMmaTensorOp::Policy::Operator::Shape, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L137)

<a id="type-ad6b15176d7d8a-5ba697"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput, kBlasMode >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L213)

<a id="type-1d5e60b7a5cd02"></a> **`DefaultEpilogueDirectStore`**。

<a id="type-1d5e60b7a5cd02-8c2674"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `DirectStoreEpilogueIterator<typename EpilogueTensorOp::OutputTileIterator::Element>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_direct_store.h#L54)

<a id="type-8cd93a4cc1415a"></a> **`DefaultEpilogueDirectStore`**。

<a id="type-8cd93a4cc1415a-8c2674"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `DirectStoreEpilogueIterator<typename EpilogueTensorOp::OutputTileIterator::Element>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_direct_store.h#L54)

<a id="type-50be192115038a"></a> **`DefaultEpilogueDirectStore`**。

<a id="type-50be192115038a-8c2674"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `DirectStoreEpilogueIterator<typename EpilogueTensorOp::OutputTileIterator::Element>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_direct_store.h#L54)

<a id="type-1e153f75192591"></a> **`DefaultEpiloguePlanarComplex`**。

<a id="type-1e153f75192591-14e497"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueVoltaTensorOp< ThreadblockShape_, WarpMmaOperator_, PartitionsK, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L94)

<a id="type-1e153f75192591-922862"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueTensorOp< ThreadblockShape_, WarpMmaOperator_, PartitionsK, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L134)

<a id="type-1e153f75192591-4fc49e"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueSimt< ThreadblockShape_, WarpMmaOperator_, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L215)

<a id="type-b6ba4b74ff3045"></a> **`DefaultEpiloguePlanarComplex`**。

<a id="type-b6ba4b74ff3045-14e497"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueVoltaTensorOp< ThreadblockShape_, WarpMmaOperator_, PartitionsK, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L94)

<a id="type-b6ba4b74ff3045-922862"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueTensorOp< ThreadblockShape_, WarpMmaOperator_, PartitionsK, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L134)

<a id="type-b6ba4b74ff3045-4fc49e"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueSimt< ThreadblockShape_, WarpMmaOperator_, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L215)

<a id="type-907ad7b4fb89be"></a> **`DefaultEpiloguePlanarComplex`**。

<a id="type-907ad7b4fb89be-14e497"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueVoltaTensorOp< ThreadblockShape_, WarpMmaOperator_, PartitionsK, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L94)

<a id="type-907ad7b4fb89be-922862"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueTensorOp< ThreadblockShape_, WarpMmaOperator_, PartitionsK, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L134)

<a id="type-907ad7b4fb89be-4fc49e"></a> 回写路径 `RealEpilogue` 在此特化采用 `DefaultEpilogueSimt< ThreadblockShape_, WarpMmaOperator_, OutputOp_, ElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_planar_complex.h#L215)

<a id="type-fab516f38219ce"></a> **`DefaultEpilogueSimt`**。

<a id="type-fab516f38219ce-332b83"></a> 访问器类型与遍历方向 `PackedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L126)

<a id="type-fab516f38219ce-74fa85"></a> 坐标步长 `StridedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorConv< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore, kRank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L134)

<a id="type-fab516f38219ce-5a2e5e"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename platform::conditional<StrideSupport == conv::StrideSupport::kUnity, PackedOutputTileIterator, StridedOutputTileIterator>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L143)

<a id="type-fab516f38219ce-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L147)

<a id="type-54886948802acb"></a> **`DefaultEpilogueSimt`**。

<a id="type-54886948802acb-e534af"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L119)

<a id="type-54886948802acb-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L126)

<a id="type-48efc15f8b53bb"></a> **`DefaultEpilogueSimt`**。

<a id="type-48efc15f8b53bb-332b83"></a> 访问器类型与遍历方向 `PackedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L126)

<a id="type-48efc15f8b53bb-74fa85"></a> 坐标步长 `StridedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorConv< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore, kRank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L134)

<a id="type-48efc15f8b53bb-5a2e5e"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename platform::conditional<StrideSupport == conv::StrideSupport::kUnity, PackedOutputTileIterator, StridedOutputTileIterator>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L143)

<a id="type-48efc15f8b53bb-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L147)

<a id="type-b1785ce7abbf41"></a> **`DefaultEpilogueSimtAffineRankN`**。

<a id="type-b1785ce7abbf41-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L299)

<a id="type-b1785ce7abbf41-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L305)

<a id="type-5b9467f33826ad"></a> **`DefaultEpilogueSimtAffineRankN`**。

<a id="type-5b9467f33826ad-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L278)

<a id="type-5b9467f33826ad-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L284)

<a id="type-c2128c6807a572"></a> **`DefaultEpilogueSimtAffineRankN`**。

<a id="type-c2128c6807a572-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L299)

<a id="type-c2128c6807a572-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L305)

<a id="type-b1f6eb729a0422"></a> **`DefaultEpilogueSimtStridedDgrad`**。

<a id="type-b1f6eb729a0422-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L220)

<a id="type-b1f6eb729a0422-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L225)

<a id="type-64d8891510efc5"></a> **`DefaultEpilogueSimtStridedDgrad`**。

<a id="type-64d8891510efc5-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L199)

<a id="type-64d8891510efc5-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L204)

<a id="type-6e19b86a8ee965"></a> **`DefaultEpilogueSimtStridedDgrad`**。

<a id="type-6e19b86a8ee965-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L220)

<a id="type-6e19b86a8ee965-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L225)

<a id="type-f60d7accb684c0"></a> **`DefaultEpilogueTensorOp`**。

<a id="type-f60d7accb684c0-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L544)

<a id="type-f60d7accb684c0-332b83"></a> 访问器类型与遍历方向 `PackedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L554)

<a id="type-f60d7accb684c0-74fa85"></a> 坐标步长 `StridedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorConv< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore, kRank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L562)

<a id="type-f60d7accb684c0-5a2e5e"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename platform::conditional<StrideSupport == conv::StrideSupport::kUnity, PackedOutputTileIterator, StridedOutputTileIterator>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L571)

<a id="type-2fb834f4875335"></a> **`DefaultEpilogueTensorOp`**。

<a id="type-2fb834f4875335-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L501)

<a id="type-2fb834f4875335-e93925"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L511)

<a id="type-ed627ee22167b3"></a> **`DefaultEpilogueTensorOp`**。

<a id="type-ed627ee22167b3-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L544)

<a id="type-ed627ee22167b3-332b83"></a> 访问器类型与遍历方向 `PackedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L554)

<a id="type-ed627ee22167b3-74fa85"></a> 坐标步长 `StridedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorConv< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore, kRank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L562)

<a id="type-ed627ee22167b3-5a2e5e"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename platform::conditional<StrideSupport == conv::StrideSupport::kUnity, PackedOutputTileIterator, StridedOutputTileIterator>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L571)

<a id="type-319e1b2d770a42"></a> **`DefaultEpilogueTensorOpAffineRankN`**。

<a id="type-319e1b2d770a42-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L742)

<a id="type-319e1b2d770a42-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L750)

<a id="type-81c46b66319d0c"></a> **`DefaultEpilogueTensorOpAffineRankN`**。

<a id="type-81c46b66319d0c-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L686)

<a id="type-81c46b66319d0c-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L694)

<a id="type-3606f3a5e2978f"></a> **`DefaultEpilogueTensorOpAffineRankN`**。

<a id="type-3606f3a5e2978f-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L742)

<a id="type-3606f3a5e2978f-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L750)

<a id="type-5deaf5e6a90271"></a> **`DefaultEpilogueTensorOpBlas3`**。

<a id="type-5deaf5e6a90271-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L108)

<a id="type-5deaf5e6a90271-5ba697"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput, kBlasMode >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L116)

<a id="type-97a23efa1189ff"></a> **`DefaultEpilogueTensorOpBlas3`**。

<a id="type-97a23efa1189ff-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L108)

<a id="type-97a23efa1189ff-5ba697"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput, kBlasMode >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L116)

<a id="type-c8f3d006a89919"></a> **`DefaultEpilogueTensorOpBlas3`**。

<a id="type-c8f3d006a89919-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L108)

<a id="type-c8f3d006a89919-5ba697"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput, kBlasMode >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L116)

<a id="type-dfdb78e4166616"></a> **`DefaultEpilogueTensorOpStridedDgrad`**。

<a id="type-dfdb78e4166616-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L651)

<a id="type-dfdb78e4166616-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L659)

<a id="type-18255f9912a7ae"></a> **`DefaultEpilogueTensorOpStridedDgrad`**。

<a id="type-18255f9912a7ae-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L595)

<a id="type-18255f9912a7ae-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L603)

<a id="type-4ae94f104300c0"></a> **`DefaultEpilogueTensorOpStridedDgrad`**。

<a id="type-4ae94f104300c0-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L651)

<a id="type-4ae94f104300c0-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L659)

<a id="type-1e6a5e61c84ab4"></a> **`DefaultEpilogueVoltaTensorOp`**。

<a id="type-1e6a5e61c84ab4-e534af"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L114)

<a id="type-1e6a5e61c84ab4-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L121)

<a id="type-1e6a5e61c84ab4-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L128)

<a id="type-3fd2cb02ea2eb8"></a> **`DefaultEpilogueVoltaTensorOp`**。

<a id="type-3fd2cb02ea2eb8-e534af"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L114)

<a id="type-3fd2cb02ea2eb8-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L121)

<a id="type-3fd2cb02ea2eb8-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L128)

<a id="type-686a4b5b092aed"></a> **`DefaultEpilogueVoltaTensorOp`**。

<a id="type-686a4b5b092aed-e534af"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L114)

<a id="type-686a4b5b092aed-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L121)

<a id="type-686a4b5b092aed-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L128)

<a id="type-2b25c6e65b7a9c"></a> **`DefaultEpilogueVoltaTensorOpAffineRankN`**。

<a id="type-2b25c6e65b7a9c-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L283)

<a id="type-2b25c6e65b7a9c-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L289)

<a id="type-2b25c6e65b7a9c-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L296)

<a id="type-143f695933853b"></a> **`DefaultEpilogueVoltaTensorOpAffineRankN`**。

<a id="type-143f695933853b-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L283)

<a id="type-143f695933853b-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L289)

<a id="type-143f695933853b-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L296)

<a id="type-dee7e8f3a699ec"></a> **`DefaultEpilogueVoltaTensorOpAffineRankN`**。

<a id="type-dee7e8f3a699ec-44c03b"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorAffineRankN< OutputTileThreadMap, ElementOutput, Rank >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L283)

<a id="type-dee7e8f3a699ec-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L289)

<a id="type-dee7e8f3a699ec-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L296)

<a id="type-be11c25a548b7d"></a> **`DefaultEpilogueVoltaTensorOpStridedDgrad`**。

<a id="type-be11c25a548b7d-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L199)

<a id="type-be11c25a548b7d-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L204)

<a id="type-be11c25a548b7d-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L211)

<a id="type-8d7458ea0d8540"></a> **`DefaultEpilogueVoltaTensorOpStridedDgrad`**。

<a id="type-8d7458ea0d8540-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L199)

<a id="type-8d7458ea0d8540-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L204)

<a id="type-8d7458ea0d8540-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L211)

<a id="type-29b2896ab0fa9f"></a> **`DefaultEpilogueVoltaTensorOpStridedDgrad`**。

<a id="type-29b2896ab0fa9f-1aaec2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L199)

<a id="type-29b2896ab0fa9f-35ca0e"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L204)

<a id="type-29b2896ab0fa9f-36075d"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorVoltaTensorOp< typename WarpMmaTensorOp::Shape, gemm::GemmShape<32, 32, 4>, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L211)

<a id="type-045165bb04953d"></a> **`DefaultEpilogueWithAbsMax`**。

<a id="type-045165bb04953d-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_absmax.h#L86)

<a id="type-045165bb04953d-252db7"></a> 访问器类型与遍历方向 `AuxOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementAuxOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_absmax.h#L96)

<a id="type-8ab778c2679630"></a> **`DefaultEpilogueWithAbsMax`**。

<a id="type-8ab778c2679630-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_absmax.h#L86)

<a id="type-8ab778c2679630-252db7"></a> 访问器类型与遍历方向 `AuxOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementAuxOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_absmax.h#L96)

<a id="type-667044ef8fb48b"></a> **`DefaultEpilogueWithBroadcastSimt`**。

<a id="type-667044ef8fb48b-2a5b87"></a> 访问器类型与遍历方向 `PackedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L91)

<a id="type-667044ef8fb48b-5059b7"></a> 坐标步长 `StridedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorConv< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore, kRank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L99)

<a id="type-667044ef8fb48b-5a2e5e"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename platform::conditional<StrideSupport == conv::StrideSupport::kUnity, PackedOutputTileIterator, StridedOutputTileIterator>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L111)

<a id="type-667044ef8fb48b-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L118)

<a id="type-bae4e932d91f19"></a> **`DefaultEpilogueWithBroadcastSimt`**。

<a id="type-bae4e932d91f19-2a5b87"></a> 访问器类型与遍历方向 `PackedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L91)

<a id="type-bae4e932d91f19-5059b7"></a> 坐标步长 `StridedOutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorConv< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout, UseCUDAStore, kRank >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L99)

<a id="type-bae4e932d91f19-5a2e5e"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename platform::conditional<StrideSupport == conv::StrideSupport::kUnity, PackedOutputTileIterator, StridedOutputTileIterator>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L111)

<a id="type-bae4e932d91f19-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L118)

<a id="type-1afc1309da0936"></a> **`DefaultEpilogueWithBroadcastSimtStridedDgrad`**。

<a id="type-1afc1309da0936-0fa2ca"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< typename Base::OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L164)

<a id="type-1afc1309da0936-a29296"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L172)

<a id="type-ea9d2b7851e0a9"></a> **`DefaultEpilogueWithBroadcastSimtStridedDgrad`**。

<a id="type-ea9d2b7851e0a9-0fa2ca"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< typename Base::OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L164)

<a id="type-ea9d2b7851e0a9-a29296"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorStridedDgrad< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L172)

<a id="type-49800f093c5ac3"></a> **`DefaultEpilogueWithBroadcastTensorOp`**。

<a id="type-49800f093c5ac3-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L90)

<a id="type-49800f093c5ac3-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L100)

<a id="type-8a4d2ed747fde6"></a> **`DefaultEpilogueWithBroadcastTensorOp`**。

<a id="type-8a4d2ed747fde6-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L221)

<a id="type-8a4d2ed747fde6-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L231)

<a id="type-22be87aaf52ac1"></a> **`DefaultEpilogueWithBroadcastTensorOp`**。

<a id="type-22be87aaf52ac1-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L221)

<a id="type-22be87aaf52ac1-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L231)

<a id="type-c0c0b5e6f7d3c8"></a> **`DefaultEpilogueWithBroadcastVoltaTensorOp`**。

<a id="type-c0c0b5e6f7d3c8-818a52"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L210)

<a id="type-c0c0b5e6f7d3c8-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L218)

<a id="type-80b23e8ba5c51e"></a> **`DefaultEpilogueWithBroadcastVoltaTensorOp`**。

<a id="type-80b23e8ba5c51e-818a52"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L341)

<a id="type-80b23e8ba5c51e-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L349)

<a id="type-9dc052fcf540d9"></a> **`DefaultEpilogueWithBroadcastVoltaTensorOp`**。

<a id="type-9dc052fcf540d9-818a52"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L341)

<a id="type-9dc052fcf540d9-72fa0f"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_broadcast.h#L349)

<a id="type-6f46ab21ec4282"></a> **`DefaultEpilogueWithReductionTensorOp`**。

<a id="type-6f46ab21ec4282-97308d"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, typename OutputOp::ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L87)

<a id="type-6f46ab21ec4282-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L92)

<a id="type-4ec71e02cf91d7"></a> **`DefaultEpilogueWithReductionTensorOp`**。

<a id="type-4ec71e02cf91d7-97308d"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, typename OutputOp::ElementTensor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L87)

<a id="type-4ec71e02cf91d7-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L92)

<a id="type-5eff6d9f040a1b"></a> **`DefaultEpilogueWithReductionTensorOp`**。

<a id="type-5eff6d9f040a1b-97308d"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, typename OutputOp::ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L87)

<a id="type-5eff6d9f040a1b-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L92)

<a id="type-d281ba61694431"></a> **`DefaultEpilogueWithReductionVoltaTensorOp`**。

<a id="type-d281ba61694431-97308d"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, typename OutputOp::ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L142)

<a id="type-d281ba61694431-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L147)

<a id="type-46cac0a3189f3b"></a> **`DefaultEpilogueWithReductionVoltaTensorOp`**。

<a id="type-46cac0a3189f3b-97308d"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, typename OutputOp::ElementTensor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L142)

<a id="type-46cac0a3189f3b-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L147)

<a id="type-4ddac43e39d80d"></a> **`DefaultEpilogueWithReductionVoltaTensorOp`**。

<a id="type-4ddac43e39d80d-97308d"></a> 访问器类型与遍历方向 `TensorTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, typename OutputOp::ElementTensor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L142)

<a id="type-4ddac43e39d80d-6cce85"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< typename Base::OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_with_reduction.h#L147)

<a id="type-cd793217f59571"></a> **`DefaultEpilogueWmmaTensorOp`**。

<a id="type-cd793217f59571-e534af"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_wmma_tensor_op.h#L112)

<a id="type-19ae5554b61df6"></a> **`DefaultEpilogueWmmaTensorOp`**。

<a id="type-19ae5554b61df6-e534af"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_wmma_tensor_op.h#L112)

<a id="type-b61010e6244207"></a> **`DefaultEpilogueWmmaTensorOp`**。

<a id="type-b61010e6244207-e534af"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput, ScatterD, PermuteDLayout >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_wmma_tensor_op.h#L112)

<a id="type-442d7e2453d30f"></a> **`DefaultFusedBiasActEpilogueTensorOp`**。

<a id="type-442d7e2453d30f-78f4b1"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/default_bias_act_epilogue_tensor_op.h#L114)

<a id="type-442d7e2453d30f-d28f79"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::FusedBiasActEpilogue< Shape, WarpMmaTensorOp, kPartitionsK, OutputTileIterator, AccumulatorFragmentIterator, OutputOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/default_bias_act_epilogue_tensor_op.h#L136)

<a id="type-83a2bea56e04ff"></a> **`DefaultFusedBiasActEpilogueTensorOp`**。

<a id="type-83a2bea56e04ff-78f4b1"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/default_bias_act_epilogue_tensor_op.h#L114)

<a id="type-83a2bea56e04ff-d28f79"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::FusedBiasActEpilogue< Shape, WarpMmaTensorOp, kPartitionsK, OutputTileIterator, AccumulatorFragmentIterator, OutputOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/default_bias_act_epilogue_tensor_op.h#L136)

<a id="type-2608b8d25011a5"></a> **`DefaultInterleavedConvEpilogue`**。

<a id="type-2608b8d25011a5-a617d2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::InterleavedConvPredicatedTileIterator< OutputTileThreadMap, ElementOutput, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L877)

<a id="type-2608b8d25011a5-ab066c"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::InterleavedEpilogue< Shape, WarpMmaTensorOp, kPartitionsK, OutputTileIterator, AccumulatorFragmentIterator, OutputOp, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L893)

<a id="type-57adfb5d4ed1a7"></a> **`DefaultInterleavedConvEpilogue`**。

<a id="type-57adfb5d4ed1a7-a617d2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::InterleavedConvPredicatedTileIterator< OutputTileThreadMap, ElementOutput, InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L821)

<a id="type-57adfb5d4ed1a7-ab066c"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::InterleavedEpilogue< Shape, WarpMmaTensorOp, kPartitionsK, OutputTileIterator, AccumulatorFragmentIterator, OutputOp, InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L837)

<a id="type-f49f3d061e89b9"></a> **`DefaultInterleavedConvEpilogue`**。

<a id="type-f49f3d061e89b9-a617d2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::InterleavedConvPredicatedTileIterator< OutputTileThreadMap, ElementOutput, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L877)

<a id="type-f49f3d061e89b9-ab066c"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::InterleavedEpilogue< Shape, WarpMmaTensorOp, kPartitionsK, OutputTileIterator, AccumulatorFragmentIterator, OutputOp, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L893)

<a id="type-27ed6f7bd9718b"></a> **`DefaultInterleavedConvThreadMapTensorOp::Detail`**。

<a id="type-27ed6f7bd9718b-a791e7"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L181)

<a id="type-ea4a2874f8ac97"></a> **`DefaultInterleavedConvThreadMapTensorOp::Detail`**。

<a id="type-ea4a2874f8ac97-a791e7"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L181)

<a id="type-88529cd37aa783"></a> **`DefaultInterleavedConvThreadMapTensorOp::Detail`**。

<a id="type-88529cd37aa783-a791e7"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L181)

<a id="type-bb647b6b4d58f9"></a> **`DefaultInterleavedEpilogueTensorOp`**。

<a id="type-bb647b6b4d58f9-5e519f"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::InterleavedPredicatedTileIterator< OutputTileThreadMap, ElementOutput, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L832)

<a id="type-bb647b6b4d58f9-ab066c"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::InterleavedEpilogue< Shape, WarpMmaTensorOp, kPartitionsK, OutputTileIterator, AccumulatorFragmentIterator, OutputOp, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L847)

<a id="type-895df4c6fe0af2"></a> **`DefaultInterleavedEpilogueTensorOp`**。

<a id="type-895df4c6fe0af2-5e519f"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::InterleavedPredicatedTileIterator< OutputTileThreadMap, ElementOutput, InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L776)

<a id="type-895df4c6fe0af2-ab066c"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::InterleavedEpilogue< Shape, WarpMmaTensorOp, kPartitionsK, OutputTileIterator, AccumulatorFragmentIterator, OutputOp, InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L791)

<a id="type-878dd91f0039dc"></a> **`DefaultInterleavedEpilogueTensorOp`**。

<a id="type-878dd91f0039dc-5e519f"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::InterleavedPredicatedTileIterator< OutputTileThreadMap, ElementOutput, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L832)

<a id="type-878dd91f0039dc-ab066c"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::InterleavedEpilogue< Shape, WarpMmaTensorOp, kPartitionsK, OutputTileIterator, AccumulatorFragmentIterator, OutputOp, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L847)

<a id="type-4a49b319170259"></a> **`DefaultInterleavedThreadMapTensorOp::Detail`**。

<a id="type-4a49b319170259-a791e7"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L132)

<a id="type-e6a4e660a5f7e0"></a> **`DefaultInterleavedThreadMapTensorOp::Detail`**。

<a id="type-e6a4e660a5f7e0-a791e7"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L132)

<a id="type-e654edd9be9b7f"></a> **`DefaultInterleavedThreadMapTensorOp::Detail`**。

<a id="type-e654edd9be9b7f-a791e7"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<ThreadblockShape::kM / WarpShape::kM, ThreadblockShape::kN / WarpShape::kN, kPartitionsK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_tensor_op.h#L132)

<a id="type-5b010514e9143d"></a> **`DefaultIteratorsTensorOp`**。

<a id="type-5b010514e9143d-caa6c3"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, ElementAccumulator, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L101)

<a id="type-5b010514e9143d-8263ca"></a> 访问器类型与遍历方向 `WarpTileIteratorMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, int32_t, 32, sizeof_bits<ElementOutput>::value, ElementsPerAccess, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L332)

<a id="type-5b010514e9143d-6a1627"></a> 访问器类型与遍历方向 `WarpTileIteratorNotMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L342)

<a id="type-5b010514e9143d-5379cd"></a> 访问器类型与遍历方向 `WarpTileIteratorMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, float, 32, sizeof_bits<ElementOutput>::value, ElementsPerAccess, 8 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L399)

<a id="type-5b010514e9143d-379b66"></a> 访问器类型与遍历方向 `WarpTileIteratorNotMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, float, layout::RowMajor >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L409)

<a id="type-23a40220ce0838"></a> **`DefaultIteratorsTensorOp`**。

<a id="type-23a40220ce0838-caa6c3"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, ElementAccumulator, layout::RowMajor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L100)

<a id="type-23a40220ce0838-8263ca"></a> 访问器类型与遍历方向 `WarpTileIteratorMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, int32_t, 32, sizeof_bits<ElementOutput>::value, ElementsPerAccess, 8 >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L293)

<a id="type-23a40220ce0838-6a1627"></a> 访问器类型与遍历方向 `WarpTileIteratorNotMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, int32_t, layout::RowMajor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L303)

<a id="type-23a40220ce0838-5379cd"></a> 访问器类型与遍历方向 `WarpTileIteratorMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOpMixed< WarpShape, InstructionShape, float, 32, sizeof_bits<ElementOutput>::value, ElementsPerAccess, 8 >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L360)

<a id="type-23a40220ce0838-379b66"></a> 访问器类型与遍历方向 `WarpTileIteratorNotMixed` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< WarpShape, InstructionShape, float, layout::RowMajor >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L370)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
