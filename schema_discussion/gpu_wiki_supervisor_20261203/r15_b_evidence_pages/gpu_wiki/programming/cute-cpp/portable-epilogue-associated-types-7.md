# PORTABLE epilogue · 构建器与关联类型（7）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-be22bf1aa3548d"></a> **`PredicatedTileIteratorPredicates`**。

<a id="type-be22bf1aa3548d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L79)

<a id="type-be22bf1aa3548d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L80)

<a id="type-c33b0a682cfed0"></a> **`PredicatedTileIteratorPredicates`**。

<a id="type-c33b0a682cfed0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L79)

<a id="type-c33b0a682cfed0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L80)

<a id="type-0ddd0313684cd8"></a> **`PredicatedTileIteratorPrefetch`**。

<a id="type-0ddd0313684cd8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L81)

<a id="type-0ddd0313684cd8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L82)

<a id="type-14d9e1bf18999a"></a> **`PredicatedTileIteratorPrefetch`**。

<a id="type-14d9e1bf18999a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L81)

<a id="type-14d9e1bf18999a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L82)

<a id="type-16a1cf12779639"></a> **`PredicatedTileIteratorStridedDgrad`**。

<a id="type-16a1cf12779639-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L81)

<a id="type-16a1cf12779639-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L82)

<a id="type-25d2a312979a6f"></a> **`PredicatedTileIteratorStridedDgrad`**。

<a id="type-25d2a312979a6f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L81)

<a id="type-25d2a312979a6f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L82)

<a id="type-bb14eed26aef0e"></a> **`PredicatedTileIteratorStridedDgrad`**。

<a id="type-bb14eed26aef0e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L81)

<a id="type-bb14eed26aef0e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L82)

<a id="type-7ebafd519a7af9"></a> **`SharedLoadIterator::add_pointer_offset`**。

<a id="type-7ebafd519a7af9-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L74)

<a id="type-7ebafd519a7af9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L75)

<a id="type-eb5f99533207a4"></a> **`SharedLoadIterator::add_pointer_offset`**。

<a id="type-eb5f99533207a4-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L74)

<a id="type-eb5f99533207a4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L75)

<a id="type-64448e1622119f"></a> **`SharedLoadIterator::add_pointer_offset`**。

<a id="type-64448e1622119f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L74)

<a id="type-64448e1622119f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L75)

<a id="type-68a736f8b592cb"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, 16, 8, 8, false>`**。

<a id="type-68a736f8b592cb-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L96)

<a id="type-68a736f8b592cb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L97)

<a id="type-ae6121d3ca9d64"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, 16, 8, 8, false>`**。

<a id="type-ae6121d3ca9d64-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L96)

<a id="type-ae6121d3ca9d64-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L97)

<a id="type-14fa1d2096fa06"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, 16, 8, 8, false>`**。

<a id="type-14fa1d2096fa06-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L96)

<a id="type-14fa1d2096fa06-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L97)

<a id="type-ec7968cca7888d"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, OutputSizeBits_, 16, 8, true>`**。

<a id="type-ec7968cca7888d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L268)

<a id="type-ec7968cca7888d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L269)

<a id="type-115ff5229b7929"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, OutputSizeBits_, 16, 8, true>`**。

<a id="type-115ff5229b7929-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L268)

<a id="type-115ff5229b7929-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L269)

<a id="type-2d6d2410c91d71"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, OutputSizeBits_, 16, 8, true>`**。

<a id="type-2d6d2410c91d71-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L268)

<a id="type-2d6d2410c91d71-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L269)

<a id="type-bd32089eec399c"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, OutputSizeBits_, 8, 8, true>`**。

<a id="type-bd32089eec399c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L437)

<a id="type-bd32089eec399c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L438)

<a id="type-80a3de0ed37358"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, OutputSizeBits_, 8, 8, true>`**。

<a id="type-80a3de0ed37358-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L437)

<a id="type-80a3de0ed37358-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L438)

<a id="type-ea14b0711ec2df"></a> **`SharedLoadIteratorMixed<ThreadMap_, Element_, 32, OutputSizeBits_, 8, 8, true>`**。

<a id="type-ea14b0711ec2df-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L437)

<a id="type-ea14b0711ec2df-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L438)

<a id="type-6d6ce85ed7f2b6"></a> **`SharedLoadIteratorPitchLinear::add_pointer_offset`**。

<a id="type-6d6ce85ed7f2b6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_linear.h#L74)

<a id="type-6d6ce85ed7f2b6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_linear.h#L75)

<a id="type-ef47282ffc10d2"></a> **`SharedLoadIteratorPitchLinear::add_pointer_offset`**。

<a id="type-ef47282ffc10d2-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_linear.h#L74)

<a id="type-ef47282ffc10d2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_linear.h#L75)

<a id="type-c963e3618d5879"></a> **`SharedLoadIteratorPitchLiner::add_pointer_offset`**。

<a id="type-c963e3618d5879-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_liner.h#L74)

<a id="type-c963e3618d5879-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_pitch_liner.h#L75)

<a id="type-133601b5bfeb2c"></a> **`SharedStorage`**。

<a id="type-133601b5bfeb2c-748b2c"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, kAccumBlockN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L223)

<a id="type-133601b5bfeb2c-f352ae"></a> 每线程片段类型 `AccumulatorFragmentType` 在此特化采用 `Array<ElementAccumulator, OutputOp::kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L226)

<a id="type-c87c9377d9b08f"></a> **`SharedStorage`**。

<a id="type-c87c9377d9b08f-748b2c"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, kAccumBlockN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L223)

<a id="type-c87c9377d9b08f-f352ae"></a> 每线程片段类型 `AccumulatorFragmentType` 在此特化采用 `Array<ElementAccumulator, OutputOp::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L226)

<a id="type-162aa10275ec40"></a> **`SharedStorage`**。

<a id="type-162aa10275ec40-748b2c"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, kAccumBlockN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L223)

<a id="type-162aa10275ec40-f352ae"></a> 每线程片段类型 `AccumulatorFragmentType` 在此特化采用 `Array<ElementAccumulator, OutputOp::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L226)

<a id="type-60233177d0fb03"></a> **`SiLu`**。

<a id="type-60233177d0fb03-6ac74a"></a> 缩放表示 `ScaledSiLu` 在此特化采用 `Scale<SiLu<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/activation.h#L419)

<a id="type-ae21623ea13cb7"></a> **`SiLu`**。

<a id="type-ae21623ea13cb7-6ac74a"></a> 缩放表示 `ScaledSiLu` 在此特化采用 `Scale<SiLu<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/activation.h#L475)

<a id="type-4503a818f9d07f"></a> **`SiLu`**。

<a id="type-4503a818f9d07f-6ac74a"></a> 缩放表示 `ScaledSiLu` 在此特化采用 `Scale<SiLu<T>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/thread/activation.h#L475)

<a id="type-903b1bb0ab7748"></a> **`SiLu`**。

<a id="type-903b1bb0ab7748-6ac74a"></a> 缩放表示 `ScaledSiLu` 在此特化采用 `Scale<SiLu<T>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/activation.h#L475)

<a id="type-ea40c5439edd52"></a> **`Sm100TmaWarpSpecializedAdapter`**。

<a id="type-ea40c5439edd52-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L565)

<a id="type-90ba40fafe3232"></a> **`Sm100TmaWarpSpecializedAdapter`**。

<a id="type-90ba40fafe3232-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/detail.hpp#L569)

<a id="type-49b2411067f190"></a> **`Sm100TmaWarpSpecializedAdapter`**。

<a id="type-49b2411067f190-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/detail.hpp#L497)

<a id="type-11a8ccf79cc075"></a> **`Sm100TmaWarpSpecializedAdapter`**。

<a id="type-11a8ccf79cc075-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/detail.hpp#L565)

<a id="type-cc35cc3ab20991"></a> **`Sm100TmaWarpSpecializedAdapter`**。

<a id="type-cc35cc3ab20991-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/detail.hpp#L565)

<a id="type-fc55d7f326d54d"></a> **`Sm100TmaWarpSpecializedAdapter`**。

<a id="type-fc55d7f326d54d-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/detail.hpp#L534)

<a id="type-5f7c98b1468d6e"></a> **`Sm90TmaWarpSpecializedAdapter`**。

<a id="type-5f7c98b1468d6e-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L271)

<a id="type-5f7c98b1468d6e-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L272)

<a id="type-5f7c98b1468d6e-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L282)

<a id="type-d409f69c6df27b"></a> **`Sm90TmaWarpSpecializedAdapter`**。

<a id="type-d409f69c6df27b-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/detail.hpp#L271)

<a id="type-d409f69c6df27b-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/detail.hpp#L272)

<a id="type-d409f69c6df27b-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/detail.hpp#L282)

<a id="type-053cfa33e220cb"></a> **`Sm90TmaWarpSpecializedAdapter`**。

<a id="type-053cfa33e220cb-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/detail.hpp#L233)

<a id="type-053cfa33e220cb-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/detail.hpp#L234)

<a id="type-053cfa33e220cb-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/detail.hpp#L244)

<a id="type-071cb2be1b8ff6"></a> **`Sm90TmaWarpSpecializedAdapter`**。

<a id="type-071cb2be1b8ff6-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L112)

<a id="type-071cb2be1b8ff6-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L113)

<a id="type-071cb2be1b8ff6-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L122)

<a id="type-ba00f1b8114804"></a> **`Sm90TmaWarpSpecializedAdapter`**。

<a id="type-ba00f1b8114804-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/detail.hpp#L271)

<a id="type-ba00f1b8114804-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/detail.hpp#L272)

<a id="type-ba00f1b8114804-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/detail.hpp#L282)

<a id="type-c47bb7c55687d9"></a> **`Sm90TmaWarpSpecializedAdapter`**。

<a id="type-c47bb7c55687d9-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/detail.hpp#L271)

<a id="type-c47bb7c55687d9-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/detail.hpp#L272)

<a id="type-c47bb7c55687d9-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/detail.hpp#L282)

<a id="type-0f6758b4925d65"></a> **`Sm90TmaWarpSpecializedAdapter`**。

<a id="type-0f6758b4925d65-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/detail.hpp#L270)

<a id="type-0f6758b4925d65-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/detail.hpp#L271)

<a id="type-0f6758b4925d65-4e96d3"></a> 张量存储类型 `TensorStorage` 随 `EpilogueOp` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/detail.hpp#L281)

<a id="type-c0f1c7d9f4447d"></a> **`TensorOpPolicy<WarpShape, OperatorShape, layout::ColumnMajor>`**。

<a id="type-c0f1c7d9f4447d-83b73b"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape<kIterations, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tensor_op_policy.h#L133)

<a id="type-245d3d67bf828e"></a> **`TensorOpPolicy<WarpShape, OperatorShape, layout::ColumnMajor>`**。

<a id="type-245d3d67bf828e-83b73b"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape<kIterations, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tensor_op_policy.h#L133)

<a id="type-15950f160ef907"></a> **`TensorOpPolicy<WarpShape, OperatorShape, layout::ColumnMajorInterleaved<InterleavedK> >`**。

<a id="type-15950f160ef907-579fbc"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape<1, WarpShape::kN / InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tensor_op_policy.h#L180)

<a id="type-20ec125855b318"></a> **`TensorOpPolicy<WarpShape, OperatorShape, layout::ColumnMajorInterleaved<InterleavedK> >`**。

<a id="type-20ec125855b318-579fbc"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape<1, WarpShape::kN / InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tensor_op_policy.h#L180)

<a id="type-2c3a26ca19f1c6"></a> **`TensorOpPolicy<WarpShape, OperatorShape, layout::ColumnMajorInterleaved<InterleavedK> >`**。

<a id="type-2c3a26ca19f1c6-579fbc"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape<1, WarpShape::kN / InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tensor_op_policy.h#L139)

<a id="type-9dc484c1378e90"></a> **`TensorOpPolicy<WarpShape, OperatorShape, layout::RowMajor>`**。

<a id="type-9dc484c1378e90-83b73b"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape<kIterations, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tensor_op_policy.h#L92)

<a id="type-a72cc929fa98b0"></a> **`TensorOpPolicy<WarpShape, OperatorShape, layout::RowMajor>`**。

<a id="type-a72cc929fa98b0-83b73b"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape<kIterations, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tensor_op_policy.h#L92)

<a id="type-4883913d000974"></a> **`TensorOpPolicy<WarpShape, OperatorShape, layout::RowMajor>`**。

<a id="type-4883913d000974-83b73b"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape<kIterations, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tensor_op_policy.h#L92)

<a id="type-432b56398447e9"></a> **`ThreadMapTestbed::ThreadMapTestbed`**。

<a id="type-432b56398447e9-6c0994"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileOptimalThreadMap< Shape, Count, Threads, ElementsPerAccess, ElementSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L230)

<a id="type-a9f552d1ec9e59"></a> **`ThreadMapTestbed::ThreadMapTestbed`**。

<a id="type-a9f552d1ec9e59-6c0994"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileOptimalThreadMap< Shape, Count, Threads, ElementsPerAccess, ElementSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L230)

<a id="type-df02a65d35f01b"></a> **`TileIteratorSimt<WarpShape_, Operator_, Element_, layout::RowMajor, MmaSimtPolicy_>::add_pointer_offset`**。

<a id="type-df02a65d35f01b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L78)

<a id="type-df02a65d35f01b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L80)

<a id="type-df02a65d35f01b-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L99)

<a id="type-9c61c4a5ee5fee"></a> **`TileIteratorSimt<WarpShape_, Operator_, Element_, layout::RowMajor, MmaSimtPolicy_>::add_pointer_offset`**。

<a id="type-9c61c4a5ee5fee-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L78)

<a id="type-9c61c4a5ee5fee-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L80)

<a id="type-9c61c4a5ee5fee-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L99)

<a id="type-f6156757e04a65"></a> **`TileIteratorSimt<WarpShape_, Operator_, Element_, layout::RowMajor, MmaSimtPolicy_>::add_pointer_offset`**。

<a id="type-f6156757e04a65-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L78)

<a id="type-f6156757e04a65-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L80)

<a id="type-f6156757e04a65-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L99)

<a id="type-29aae141e3147e"></a> **`TileIteratorSimtCanonical`**。

<a id="type-29aae141e3147e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L554)

<a id="type-29aae141e3147e-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L573)

<a id="type-fefc66f04b7ab5"></a> **`TileIteratorSimtCanonical`**。

<a id="type-fefc66f04b7ab5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L554)

<a id="type-fefc66f04b7ab5-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L573)

<a id="type-4ca0a907984ec6"></a> **`TileIteratorSimtCanonical`**。

<a id="type-4ca0a907984ec6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L554)

<a id="type-4ca0a907984ec6-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L573)

<a id="type-863818722e388d"></a> **`TileIteratorSimtDirect2dConv::add_pointer_offset`**。

<a id="type-863818722e388d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L426)

<a id="type-863818722e388d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L429)

<a id="type-863818722e388d-11d374"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape<ThreadOutputShape::kNHW, ThreadOutputShape::kC>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L435)

<a id="type-863818722e388d-21f2a7"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape<ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L440)

<a id="type-863818722e388d-b62cd8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<ThreadShape::kRow, ThreadShape::kColumn / MmaSimtPolicy::LaneMmaShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L443)

<a id="type-863818722e388d-ea80d6"></a> 累加器表示 `AccumulatorTile` 随 `Operator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L447)

<a id="type-83c96bfd909491"></a> **`TileIteratorSimtDirect2dConv::add_pointer_offset`**。

<a id="type-83c96bfd909491-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L426)

<a id="type-83c96bfd909491-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L429)

<a id="type-83c96bfd909491-11d374"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape<ThreadOutputShape::kNHW, ThreadOutputShape::kC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L435)

<a id="type-83c96bfd909491-21f2a7"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape<ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L440)

<a id="type-83c96bfd909491-b62cd8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<ThreadShape::kRow, ThreadShape::kColumn / MmaSimtPolicy::LaneMmaShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L443)

<a id="type-83c96bfd909491-ea80d6"></a> 累加器表示 `AccumulatorTile` 随 `Operator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L447)

<a id="type-898a3df344c9b3"></a> **`TileIteratorSimtDirect2dConv::add_pointer_offset`**。

<a id="type-898a3df344c9b3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L426)

<a id="type-898a3df344c9b3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L429)

<a id="type-898a3df344c9b3-11d374"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape<ThreadOutputShape::kNHW, ThreadOutputShape::kC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L435)

<a id="type-898a3df344c9b3-21f2a7"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape<ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L440)

<a id="type-898a3df344c9b3-b62cd8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<ThreadShape::kRow, ThreadShape::kColumn / MmaSimtPolicy::LaneMmaShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L443)

<a id="type-898a3df344c9b3-ea80d6"></a> 累加器表示 `AccumulatorTile` 随 `Operator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L447)

<a id="type-3d45bfb3c61ec6"></a> **`TileIteratorSimtDirectConv::add_pointer_offset`**。

<a id="type-3d45bfb3c61ec6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L267)

<a id="type-3d45bfb3c61ec6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L269)

<a id="type-3d45bfb3c61ec6-6f694a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L283)

<a id="type-281224dac4d2e7"></a> **`TileIteratorSimtDirectConv::add_pointer_offset`**。

<a id="type-281224dac4d2e7-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L267)

<a id="type-281224dac4d2e7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L269)

<a id="type-281224dac4d2e7-6f694a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L283)

<a id="type-62efda69d8062c"></a> **`TileIteratorSimtDirectConv::add_pointer_offset`**。

<a id="type-62efda69d8062c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L267)

<a id="type-62efda69d8062c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L269)

<a id="type-62efda69d8062c-6f694a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L283)

<a id="type-d15e4a6c12d88a"></a> **`TileIteratorTensorOp<WarpShape_, OperatorShape_, Element_, layout::ColumnMajorInterleaved<InterleavedK> >::add_pointer_offset`**。

<a id="type-d15e4a6c12d88a-4d286c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L254)

<a id="type-d15e4a6c12d88a-a7d3d2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `Layout`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L255)

<a id="type-d15e4a6c12d88a-158708"></a> 张量引用将元素 `Element` 与实际布局 `TensorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L257)

<a id="type-d466c7cf7aee41"></a> **`TileIteratorTensorOp<WarpShape_, OperatorShape_, Element_, layout::ColumnMajorInterleaved<InterleavedK> >::add_pointer_offset`**。

<a id="type-d466c7cf7aee41-4d286c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L254)

<a id="type-d466c7cf7aee41-a7d3d2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `Layout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L255)

<a id="type-d466c7cf7aee41-158708"></a> 张量引用将元素 `Element` 与实际布局 `TensorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L257)

<a id="type-c72d51d7c9c79c"></a> **`TileIteratorTensorOp<WarpShape_, OperatorShape_, Element_, layout::ColumnMajorInterleaved<InterleavedK> >::add_pointer_offset`**。

<a id="type-c72d51d7c9c79c-4d286c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L254)

<a id="type-c72d51d7c9c79c-a7d3d2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `Layout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L255)

<a id="type-c72d51d7c9c79c-158708"></a> 张量引用将元素 `Element` 与实际布局 `TensorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L257)

<a id="type-c93f5aea3ee10b"></a> **`TileIteratorTensorOp<WarpShape_, OperatorShape_, Element_, layout::RowMajor>::add_pointer_offset`**。

<a id="type-c93f5aea3ee10b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L75)

<a id="type-c93f5aea3ee10b-a7d3d2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `Layout`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L77)

<a id="type-c93f5aea3ee10b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L78)

<a id="type-1bed2c96101b06"></a> **`TileIteratorTensorOp<WarpShape_, OperatorShape_, Element_, layout::RowMajor>::add_pointer_offset`**。

<a id="type-1bed2c96101b06-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L75)

<a id="type-1bed2c96101b06-a7d3d2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `Layout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L77)

<a id="type-1bed2c96101b06-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L78)

<a id="type-5adf33f02f413f"></a> **`TileIteratorTensorOp<WarpShape_, OperatorShape_, Element_, layout::RowMajor>::add_pointer_offset`**。

<a id="type-5adf33f02f413f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L75)

<a id="type-5adf33f02f413f-a7d3d2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `Layout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L77)

<a id="type-5adf33f02f413f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L78)

<a id="type-02f398e9d02bdc"></a> **`TileIteratorTensorOpCanonical`**。

<a id="type-02f398e9d02bdc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L453)

<a id="type-b8c67fd3cf71b3"></a> **`TileIteratorTensorOpCanonical`**。

<a id="type-b8c67fd3cf71b3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L453)

<a id="type-2f3b5909ab4fe2"></a> **`TileIteratorTensorOpCanonical`**。

<a id="type-2f3b5909ab4fe2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op.h#L453)

<a id="type-febee599f85f62"></a> **`TileIteratorTensorOpMixed`**。

<a id="type-febee599f85f62-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L76)

<a id="type-febee599f85f62-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L79)

<a id="type-8cdf6340dfca8a"></a> **`TileIteratorTensorOpMixed`**。

<a id="type-8cdf6340dfca8a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L76)

<a id="type-8cdf6340dfca8a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L79)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
