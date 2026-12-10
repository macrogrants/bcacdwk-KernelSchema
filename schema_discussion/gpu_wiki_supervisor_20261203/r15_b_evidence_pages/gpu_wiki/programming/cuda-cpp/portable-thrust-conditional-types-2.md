# PORTABLE thrust · 复合类型与条件选择（2）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-4cd4924c501934e"></a> `::TestTaggedReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `tagged_ref, other_ref` 成立）。 [原特化第 541 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L541)

<a id="pred-9188c5ebdd361ae"></a> `::TestTaggedReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `tagged_ref, other_ref` 成立）。 [原特化第 531 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L531)

<a id="pred-c446c11277e35c6"></a> `::TestTaggedReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `tagged_ref, other_ref` 成立）。 [原特化第 542 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L542)

<a id="pred-58254de7f9348e6"></a> `::TestTaggedReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `is_pointer_system_convertible` 必须对 `typename tagged_ref::pointer, typename other_ref::pointer` 成立）。 [原特化第 528 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L528)

<a id="pred-f53b6ba3fb5bb4a"></a> `::TestTaggedReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `is_pointer_system_convertible` 必须对 `typename tagged_ref::pointer, typename other_ref::pointer` 成立）。 [原特化第 539 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L539)

<a id="pred-07c5469509d3715"></a> `::test_is_contiguous_iterator`。编译期类型判定 `is_contiguous_iterator` 必须对 `thrust::device_ptr<T>` 成立。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_contiguous_iterator.cu#L33)

<a id="pred-09a5d7ec367763e"></a> `::test_try_unwrap_contiguous_iterator`。编译期类型判定 `check_unwrapped_iterator` 必须对 `thrust::device_ptr<T const>, T const*, expect_pointer` 成立。 [原特化第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_contiguous_iterator.cu#L103)

<a id="pred-14a3ef66e22c9e8"></a> `::test_try_unwrap_contiguous_iterator`。编译期类型判定 `check_unwrapped_iterator` 必须对 `thrust::device_ptr<T>, T*, expect_pointer` 成立。 [原特化第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_contiguous_iterator.cu#L102)

<a id="pred-0ac48623e45f16d"></a> `TestRadixSortDispatch`。编译期类型判定 `can_use_primitive_sort` 必须对 `T, greater<>` 成立。 [原特化第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L140)

<a id="pred-50fdf51c9c14705"></a> `TestRadixSortDispatch`。编译期类型判定 `can_use_primitive_sort` 必须对 `T, greater<>` 成立。 [原特化第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L142)

<a id="pred-032586d37a7af39"></a> `TestRadixSortDispatch`。编译期类型判定 `can_use_primitive_sort` 必须对 `T, greater<T>` 成立。 [原特化第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L135)

<a id="pred-9bf63c24b1a0a51"></a> `TestRadixSortDispatch`。编译期类型判定 `can_use_primitive_sort` 必须对 `T, greater<T>` 成立。 [原特化第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L137)

<a id="pred-9b3af0c64eeaec7"></a> `TestRadixSortDispatch`。编译期类型判定 `can_use_primitive_sort` 必须对 `T, less<>` 成立。 [原特化第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L139)

<a id="pred-9da7ddca44af64d"></a> `TestRadixSortDispatch`。编译期类型判定 `can_use_primitive_sort` 必须对 `T, less<>` 成立。 [原特化第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L141)

<a id="pred-58e34213692dcd8"></a> `TestRadixSortDispatch`。编译期类型判定 `can_use_primitive_sort` 必须对 `T, less<T>` 成立。 [原特化第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L134)

<a id="pred-983e05ef5134c63"></a> `TestRadixSortDispatch`。编译期类型判定 `can_use_primitive_sort` 必须对 `T, less<T>` 成立。 [原特化第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/sort.cu#L136)

[返回PORTABLE thrust 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
