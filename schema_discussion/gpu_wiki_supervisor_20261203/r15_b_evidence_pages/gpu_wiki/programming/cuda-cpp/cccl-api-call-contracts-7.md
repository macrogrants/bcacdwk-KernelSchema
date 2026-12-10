# cccl · 按真实参数检查库调用（7）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-d939a98c7e45b"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `sys`, `vec.begin()`, `vec.begin()`, `vec.begin()`, `vec.begin()`, `vec.begin()`, `0`, `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L297)

<a id="api-0e814d21ee4b6"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `0`, `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L178)

<a id="api-b1e6143fa9662"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L112)

<a id="api-a64941a01df5b"></a> **`transform_if`**。仅对谓词成立的输入位置执行变换。实参 `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `thrust::retag<my_tag>(vec.begin())`, `0`, `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L326)

<a id="api-1a7836b915048"></a> **`transform_if`**（`::ForwardIterator transform_if_n`）。仅对谓词成立的输入位置执行变换。实参 `exec`, `first1`, `first1 + count`, `first2`, `stencil`, `result`, `binary_op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L360)

<a id="api-b35af9fce56da"></a> **`transform_if`**（`::ForwardIterator transform_if_n`）。仅对谓词成立的输入位置执行变换。实参 `exec`, `first`, `first + count`, `result`, `op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L295)

<a id="api-aab0f13aa181a"></a> **`transform_if`**（`::ForwardIterator transform_if_n`）。仅对谓词成立的输入位置执行变换。实参 `exec`, `first`, `first + count`, `stencil`, `result`, `op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L324)

<a id="api-1aea3c491dcc5"></a> **`transform_if`**（`::OutputIterator gather_if`）。仅对谓词成立的输入位置执行变换。实参 `exec`, `thrust::make_permutation_iterator(input_first, map_first)`, `thrust::make_permutation_iterator(input_first, map_last)`, `stencil`, `result`, `::cuda::std::identity{}`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/gather.inl#L71)

<a id="api-ec8dca5035450"></a> **`transform_if`**（`::TestTransformIfUnaryDispatchExplicit`）。仅对谓词成立的输入位置执行变换。实参 `sys`, `vec.begin()`, `vec.begin()`, `vec.begin()`, `0`, `0`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L158)

<a id="api-70be235536f4b"></a> **`transform_if`**（`::_CCCL_HOST_DEVICE gather_if`）。仅对谓词成立的输入位置执行变换。实参 `policy`, `thrust::make_permutation_iterator(items, map_first)`, `thrust::make_permutation_iterator(items, map_last)`, `stencil`, `result`, `::cuda::std::identity{}`, `predicate`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/gather.h#L47)

<a id="api-99c61c4fa9b78"></a> **`transform_if`**（`::_CCCL_HOST_DEVICE replace`）。仅对谓词成立的输入位置执行变换。实参 `policy`, `first`, `last`, `first`, `CUB_NS_QUALIFIER::detail::__return_constant<T>{new_value}`, `thrust::detail::equal_to_value<T>{old_value}`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/replace.h#L27)

<a id="api-58d4ae689601a"></a> **`transform_if`**（`::_CCCL_HOST_DEVICE replace_if`）。仅对谓词成立的输入位置执行变换。实参 `policy`, `first`, `last`, `first`, `CUB_NS_QUALIFIER::detail::__return_constant<T>{new_value}`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/replace.h#L40)

<a id="api-3273b9e310902"></a> **`transform_if`**（`::_CCCL_HOST_DEVICE replace_if`）。仅对谓词成立的输入位置执行变换。实参 `policy`, `first`, `last`, `stencil`, `first`, `CUB_NS_QUALIFIER::detail::__return_constant<T>{new_value}`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/replace.h#L52)

<a id="api-c9e07b74ae678"></a> **`transform_if`**（`::_CCCL_HOST_DEVICE scatter_if`）。仅对谓词成立的输入位置执行变换。实参 `policy`, `first`, `last`, `stencil`, `thrust::make_permutation_iterator(result, map)`, `::cuda::proclaim_copyable_arguments(::cuda::std::identity{})`, `predicate`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scatter.h#L48)

<a id="api-7a92d7cd5da8a"></a> **`transform_if`**（`::negate_if`）。仅对谓词成立的输入位置执行变换。实参 `policy(alloc, launch)`, `input.begin()`, `input.end()`, `output.begin()`, `transform_op`, `select_op`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if.cu#L30)

<a id="api-d5e013fc5ea79"></a> **`transform_if`**（`::negate_if_stencil`）。仅对谓词成立的输入位置执行变换。实参 `policy(alloc, launch)`, `input.begin()`, `input.end()`, `stencil.begin()`, `output.begin()`, `transform_op`, `select_op`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L31)

<a id="api-17494dbb8246c"></a> **`transform_if`**（`::scatter_if`）。仅对谓词成立的输入位置执行变换。实参 `exec`, `first`, `last`, `stencil`, `thrust::make_permutation_iterator(output, map)`, `::cuda::std::identity{}`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scatter.inl#L66)

<a id="api-cc110e4027490"></a> **`transform_if`**（`::transform_if`）。仅对谓词成立的输入位置执行变换。实参 `select_system(system1, system2)`, `first`, `last`, `result`, `op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/transform.h#L498)

<a id="api-944e4ba052035"></a> **`transform_if`**（`::transform_if`）。仅对谓词成立的输入位置执行变换。实参 `select_system(system1, system2, system3)`, `first`, `last`, `stencil`, `result`, `op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/transform.h#L676)

<a id="api-8bf2fedbfc7ec"></a> **`transform_if`**（`::transform_if`）。仅对谓词成立的输入位置执行变换。实参 `select_system(system1, system2, system3, system4)`, `first1`, `last1`, `first2`, `stencil`, `result`, `binary_op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/transform.h#L878)

<a id="api-d93370b471330"></a> **`transform_if`**（`::transform_if_n`）。仅对谓词成立的输入位置执行变换。实参 `first1`, `first1 + count`, `first2`, `stencil`, `result`, `binary_op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L378)

<a id="api-e9bafefa88f9c"></a> **`transform_if`**（`::transform_if_n`）。仅对谓词成立的输入位置执行变换。实参 `first`, `first + count`, `result`, `op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L306)

<a id="api-07e29b405cb24"></a> **`transform_if`**（`::transform_if_n`）。仅对谓词成立的输入位置执行变换。实参 `first`, `first + count`, `stencil`, `result`, `op`, `pred`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L340)

<a id="api-f10ed0b3b5c7c"></a> **`transform_reduce`**（`::main`）。先映射各输入，再用指定初值与二元运算归约。实参 `thrust::make_zip_iterator(thrust::counting_iterator<int>(0), data.begin())`, `thrust::make_zip_iterator(cuda::std::tuple(thrust::counting_iterator<int>(0), data.begin())) + data.size()`, `unary_op`, `init`, `binary_op`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L113)

<a id="api-f305961ffb94a"></a> **`transform_reduce`**（`::minmax_element`）。先映射各输入，再用指定初值与二元运算归约。实参 `exec`, `thrust::make_zip_iterator(first, thrust::counting_iterator<IndexType>(0))`, `thrust::make_zip_iterator(first, thrust::counting_iterator<IndexType>(0)) + (last - first)`, `detail::duplicate_tuple<InputType, IndexType>()`, `detail::duplicate_tuple<InputType, IndexType>()( ::cuda::std::tuple<InputType, IndexType>(thrust::detail::get_iterator_value(derived_cast(exec), first), 0))`, `detail::minmax_element_reduction<InputType, IndexType, BinaryPredicate>(comp)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L223)

[返回cccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
