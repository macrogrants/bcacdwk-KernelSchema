# PORTABLE thrust · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e95a71424f9135"></a> **`zip_transform`**。

<a id="type-e95a71424f9135-ba304d"></a> 元素表示 `element_types` 在此特化采用 `nvbench::type_list<std::int8_t, std::int16_t, float, double, __int128>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/zip_transform.cu#L21)

<a id="type-eead99dcfb86f7"></a> **`babelstream`**。

<a id="type-eead99dcfb86f7-ba304d"></a> 元素表示 `element_types` 在此特化采用 `nvbench::type_list<std::int8_t, std::int16_t, float, double, __int128>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/babelstream.cu#L21)

<a id="type-e9682607b30625"></a> **`pair`**。条件 `编译分支 _CCCL_DOXYGEN_INVOKED`。

<a id="type-e9682607b30625-96530c"></a> 元素表示 `tuple_element` 在此特化采用 `::cuda::std::tuple_element<N, T>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/pair.h#L48)

<a id="type-74a645eb2632f1"></a> **`tuple`**。条件 `编译分支 _CCCL_DOXYGEN_INVOKED`。

<a id="type-74a645eb2632f1-96530c"></a> 元素表示 `tuple_element` 在此特化采用 `::cuda::std::tuple_element<N, T>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/tuple.h#L58)

<a id="type-803a7a3db15944"></a> **`::TestPermutationIteratorHostDeviceGather`**。

<a id="type-803a7a3db15944-80b437"></a> 访问器类型与遍历方向 `DeviceIterator` 在此特化采用 `DeviceVector::iterator`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/permutation_iterator.cu#L177)

<a id="type-e1dd5acf0619fa"></a> **`::TestPermutationIteratorHostDeviceScatter`**。

<a id="type-e1dd5acf0619fa-80b437"></a> 访问器类型与遍历方向 `DeviceIterator` 在此特化采用 `DeviceVector::iterator`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/permutation_iterator.cu#L214)

<a id="type-edf8962ee0175e"></a> **`SetOpAgent::PtxPlan::namespace`**。条件 `编译分支 _CCCL_CUDA_COMPILATION()`。

<a id="type-edf8962ee0175e-bcf0ae"></a> tile 的表示 `TilePrefixCallback` 在此特化采用 `cub::TilePrefixCallbackOp<Size, ::cuda::std::plus<>, ScanTileState>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L268)

<a id="type-2f992fdd091fd6"></a> **`SetOpAgent::namespace`**。条件 `编译分支 _CCCL_CUDA_COMPILATION()`。

<a id="type-2f992fdd091fd6-3fdcd6"></a> tile 的表示 `ScanTileState` 在此特化采用 `cub::ScanTileState<Size>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L251)

<a id="type-619d4e23a6488d"></a> **`TestUniqueByKey::operator()`**。

<a id="type-619d4e23a6488d-2af661"></a> 访问器类型与遍历方向 `DeviceKeyIterator` 在此特化采用 `typename thrust::device_vector<K>::iterator`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L243)

<a id="type-619d4e23a6488d-f42255"></a> 访问器类型与遍历方向 `DeviceValIterator` 在此特化采用 `typename thrust::device_vector<V>::iterator`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L244)

<a id="type-619d4e23a6488d-6bb821"></a> 访问器类型与遍历方向 `DeviceIteratorPair` 在此特化采用 `typename cuda::std::pair<DeviceKeyIterator, DeviceValIterator>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L247)

<a id="type-876e60a48ad87a"></a> **`TestUniqueCopyByKey::operator()`**。

<a id="type-876e60a48ad87a-2af661"></a> 访问器类型与遍历方向 `DeviceKeyIterator` 在此特化采用 `typename thrust::device_vector<K>::iterator`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L287)

<a id="type-876e60a48ad87a-f42255"></a> 访问器类型与遍历方向 `DeviceValIterator` 在此特化采用 `typename thrust::device_vector<V>::iterator`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L288)

<a id="type-876e60a48ad87a-6bb821"></a> 访问器类型与遍历方向 `DeviceIteratorPair` 在此特化采用 `typename cuda::std::pair<DeviceKeyIterator, DeviceValIterator>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L291)

<a id="type-bb8c2d6c2ccba1"></a> **`pointer_traits::namespace`**。

<a id="type-bb8c2d6c2ccba1-ec34fd"></a> 元素表示 `element_type` 在此特化采用 `typename pointer_element<Ptr>::type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits/pointer_traits.h#L164)

<a id="type-9b91c1ecebe976"></a> **`pointer_traits<T*>::namespace`**。

<a id="type-9b91c1ecebe976-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits/pointer_traits.h#L197)

<a id="type-3a7ac83d2468c6"></a> **`pointer_traits<const void*>::namespace`**。

<a id="type-3a7ac83d2468c6-24d227"></a> 元素表示 `element_type` 在此特化采用 `const void`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits/pointer_traits.h#L254)

<a id="type-aa2642bc6f1354"></a> **`pointer_traits<void*>::namespace`**。

<a id="type-aa2642bc6f1354-bf7108"></a> 元素表示 `element_type` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/type_traits/pointer_traits.h#L226)

[返回PORTABLE thrust 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
