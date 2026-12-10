# PORTABLE conv · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## accessor.conversion.pass · `::test_host_device_accessor_conversions`

<a id="gate-8fd2bd4d018bbf90"></a> `decltype(wrapper_acc1)`、`WrapperA` 必须满足“类型相同”。 [cccl@87686768 第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L244)

<a id="gate-06cf4cdc53190e37"></a> `decltype(wrapper_acc2)`、`decltype(wrapper_acc1)` 必须满足“类型相同”。 [cccl@87686768 第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L250)

<a id="gate-aa3c0a6597dd55dc"></a> `decltype(wrapper_acc_const1)`、`WrapperAconst` 必须满足“类型相同”。 [cccl@87686768 第 246 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L246)

<a id="gate-36fa50c8fa24b0c0"></a> `decltype(wrapper_acc_const2)`、`decltype(wrapper_acc_const1)` 必须满足“类型相同”。 [cccl@87686768 第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L252)

## accessor.restrict.conversion.pass · `::test_host_device_accessor_conversions`

<a id="gate-3b3f3d17a72b70c8"></a> `decltype(wrapper_acc1)`、`WrapperA` 必须满足“类型相同”。 [cccl@87686768 第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.conversion.pass.cpp#L186)

<a id="gate-99930058d387db2e"></a> `decltype(wrapper_acc2)`、`decltype(wrapper_acc1)` 必须满足“类型相同”。 [cccl@87686768 第 192 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.conversion.pass.cpp#L192)

<a id="gate-70293c5c7908e79e"></a> `decltype(wrapper_acc_const1)`、`WrapperAconst` 必须满足“类型相同”。 [cccl@87686768 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.conversion.pass.cpp#L188)

<a id="gate-6b523d51a43a641a"></a> `decltype(wrapper_acc_const2)`、`decltype(wrapper_acc_const1)` 必须满足“类型相同”。 [cccl@87686768 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.conversion.pass.cpp#L194)

## b2b_conv2d_run · `B2bNonFusedConv2dRun`

<a id="gate-8dab01410070257e"></a> `kConvolutionalOperator` 必须等于 `Conv2d1::kConvolutionalOperator`。 [cutlass@e8ecfad7 第 78 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_conv2d_run.h#L78)

## b2b_interleaved_conv2d_run · `B2bInterleavedNonFusedConv2dRun`

<a id="gate-8f1823f9c1e1ba4e"></a> `kConvolutionalOperator` 必须等于 `Conv2d1::kConvolutionalOperator`。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_interleaved_conv2d_run.h#L79)

## conv · `ConvReferenceImpl::ConvReferenceImpl`

<a id="gate-f004ea0cae46f36f"></a> `rank(ShapePadding{})` 必须等于 `rank(ShapeDilation{})`。 [cutlass@e8ecfad7 第 186 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/conv.hpp#L186)

<a id="gate-48cb78265757cc69"></a> `rank(ShapePadding{})` 必须等于 `rank(StrideTraversal{})`。 [cutlass@e8ecfad7 第 187 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/conv.hpp#L187)

## conv3d_dgrad_output_gradient_tile_access_iterator_optimized · `Conv3dDgradOutputGradientTileAccessIteratorOptimized`

<a id="gate-3ca5584787a4616b"></a> `StrideSupport_` 必须等于 `conv::StrideSupport::kUnity`。 [cutlass@e8ecfad7 第 74 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L74)

<a id="gate-1f6672a5c30606e1"></a> `ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [cutlass@e8ecfad7 第 101 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L101)

## conv3d_fprop_activation_tile_access_iterator_optimized · `Conv3dFpropActivationTileAccessIteratorOptimized`

<a id="gate-c9bc04ba7e3836c4"></a> `ThreadMap::Iterations::kContiguous` 必须等于 `1`。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_optimized.h#L97)

## conv_operation_3x · `::coord_to_array_strides`

<a id="gate-2fb8329b150afb62"></a> `Rank` 最小为 `0`。 [cutlass@e8ecfad7 第 84 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L84)

## conv_operation_3x · `::vector_to_array_strides`

<a id="gate-9bc9d3bd49d6f67c"></a> `Size` 必须不同于 `0`。 [cutlass@e8ecfad7 第 66 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L66)

## conv_operation_3x · `ConvOperation3x`

<a id="gate-e62b59788f33e8a8"></a> 以下任选一项：（`Operator::NumSpatialDimensions` 必须等于 `2`）；（`Operator::NumSpatialDimensions` 必须等于 `3`）。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L98)

## conv_operation_3x · `ConvOperation3x::ConvOperation3x`

<a id="gate-8ab7f797a8e8df98"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L130)

## conv_operation_3x · `ConvOperation3x::set_last_successful_config`

<a id="gate-812920c5fc481467"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 404 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L404)

## conv_operation_3x · `ConvOperation3x::update_operator_arguments_from_configuration`

<a id="gate-c0e69002f66c0661"></a> 当 `条件分支 (num_spatial_dims != 3)，前项的 else 分支` 生效时，`Stride`、`cutlass::Coord<4>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 789 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L789)

## conv_operation_3x · `ConvOperation3x::update_operator_arguments_from_configuration_2d_or_3d`

<a id="gate-baa0d249112b07ab"></a> 当 `条件分支 (Operator::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (Operator::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L210)

## conversion.pass · `::mixin_layout`

<a id="gate-059c2a415bbc51b6"></a> `const cuda::std::layout_right::mapping<cuda::std::dextents<size_t`、`1>>&, cuda::std::layout_left::mapping<cuda::std::dextents<int, 1>>` 必须不满足“可转换到后者”。 [cccl@87686768 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L204)


<a id="gate-c569323786b240bd"></a> `const cuda::std::layout_right::mapping<cuda::std::dextents<size_t`、`1>>&, cuda::std::layout_left::mapping<cuda::std::dextents<int, 1>>` 必须不满足“可转换到后者”。 [cccl@87686768 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L204)

<a id="gate-55072fc467161c4a"></a> `const cuda::std::layout_right::mapping<cuda::std::dextents<size_t`、`1>>&, cuda::std::layout_left::mapping<cuda::std::dextents<int, 1>>` 必须不满足“可转换到后者”。 [cccl@87686768 第 203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L203)

<a id="gate-6c0edd0d3aff2955"></a> `const cuda::std::layout_right::mapping<cuda::std::dextents<size_t`、`1>>&, cuda::std::layout_left::mapping<cuda::std::dextents<int, 1>>` 必须不满足“可转换到后者”。 [cccl@87686768 第 197 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L197)

<a id="gate-fa2c1607953a9d12"></a> `const cuda::std::layout_right::mapping<cuda::std::dextents<int`、`1>>&, cuda::std::layout_left::mapping<cuda::std::dextents<int, 1>>` 必须满足“可转换到后者”。 [cccl@87686768 第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L191)


<a id="gate-7cb9d5e73ce8b9c7"></a> `const cuda::std::layout_right::mapping<cuda::std::dextents<int`、`1>>&, cuda::std::layout_left::mapping<cuda::std::dextents<int, 1>>` 必须满足“可转换到后者”。 [cccl@87686768 第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L191)

<a id="gate-c5a9be5abacc46c8"></a> `const cuda::std::layout_right::mapping<cuda::std::dextents<int`、`1>>&, cuda::std::layout_left::mapping<cuda::std::dextents<int, 1>>` 必须满足“可转换到后者”。 [cccl@87686768 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L190)

<a id="gate-b4b34d95752f8cae"></a> `const cuda::std::layout_right::mapping<cuda::std::dextents<int`、`1>>&, cuda::std::layout_left::mapping<cuda::std::dextents<int, 1>>` 必须满足“可转换到后者”。 [cccl@87686768 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L189)

## conversion.pass · `::test`

<a id="gate-52fda8f410d2f206"></a> `cuda::std::is_constructible<ToA, FromA>::value` 必须等于 `constructible_nonconst_acc`。 [cccl@87686768 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L259)


<a id="gate-f5b3707ebc1b19c9"></a> `cuda::std::is_constructible<ToA, FromA>::value` 必须等于 `constructible_nonconst_acc`。 [cccl@87686768 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L259)

<a id="gate-852f9d724fb33348"></a> `cuda::std::is_constructible<ToA, FromA>::value` 必须等于 `constructible_nonconst_acc`。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L258)

<a id="gate-e4cc50a2eaf97207"></a> `cuda::std::is_constructible<ToA, const FromA&>::value` 必须等于 `constructible_constref_acc`。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L258)


<a id="gate-b0e7c75701507645"></a> `cuda::std::is_constructible<ToA, const FromA&>::value` 必须等于 `constructible_constref_acc`。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L258)

<a id="gate-896fb1b2fb6338d7"></a> `cuda::std::is_constructible<ToA, const FromA&>::value` 必须等于 `constructible_constref_acc`。 [cccl@87686768 第 257 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L257)

<a id="gate-d540c4f47d427164"></a> `cuda::std::is_constructible<typename ToA::data_handle_type, const typename FromA::data_handle_type&>::value` 必须等于 `constructible_constref_handle`。 [cccl@87686768 第 260 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L260)


<a id="gate-4080f8e792b2b2c4"></a> `cuda::std::is_constructible<typename ToA::data_handle_type, const typename FromA::data_handle_type&>::value` 必须等于 `constructible_constref_handle`。 [cccl@87686768 第 260 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L260)

<a id="gate-75b9945c1c686cf9"></a> `cuda::std::is_constructible<typename ToA::data_handle_type, const typename FromA::data_handle_type&>::value` 必须等于 `constructible_constref_handle`。 [cccl@87686768 第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L259)

<a id="gate-60709fc042ad249b"></a> `cuda::std::is_constructible<typename ToA::data_handle_type, typename FromA::data_handle_type>::value` 必须等于 `constructible_nonconst_handle`。 [cccl@87686768 第 264 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L264)


<a id="gate-08b15b0c8133c7ef"></a> `cuda::std::is_constructible<typename ToA::data_handle_type, typename FromA::data_handle_type>::value` 必须等于 `constructible_nonconst_handle`。 [cccl@87686768 第 264 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L264)

<a id="gate-1e3ea9aa9f669014"></a> `cuda::std::is_constructible<typename ToA::data_handle_type, typename FromA::data_handle_type>::value` 必须等于 `constructible_nonconst_handle`。 [cccl@87686768 第 263 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L263)

<a id="gate-90b37bae0aae91ee"></a> `cuda::std::is_constructible_v<ToA, FromA>` 必须等于 `constructible_nonconst_acc`。 [cccl@87686768 第 249 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L249)

<a id="gate-f664a59f2c5db0d7"></a> `cuda::std::is_constructible_v<ToA, const FromA&>` 必须等于 `constructible_constref_acc`。 [cccl@87686768 第 248 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L248)

<a id="gate-eb71ae1e7f466d12"></a> `cuda::std::is_constructible_v<typename ToA::data_handle_type, const typename FromA::data_handle_type&>` 必须等于 `constructible_constref_handle`。 [cccl@87686768 第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L250)

<a id="gate-e10206695440270b"></a> `cuda::std::is_constructible_v<typename ToA::data_handle_type, typename FromA::data_handle_type>` 必须等于 `constructible_nonconst_handle`。 [cccl@87686768 第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L252)

<a id="gate-44d17e697ec83c45"></a> `cuda::std::is_convertible<FromA, ToA>::value` 必须等于 `convertible_nonconst_acc`。 [cccl@87686768 第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L268)


<a id="gate-8cfd42050a1ed213"></a> `cuda::std::is_convertible<FromA, ToA>::value` 必须等于 `convertible_nonconst_acc`。 [cccl@87686768 第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L268)

<a id="gate-065b648a4e80b4ea"></a> `cuda::std::is_convertible<FromA, ToA>::value` 必须等于 `convertible_nonconst_acc`。 [cccl@87686768 第 267 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L267)

<a id="gate-8b3d1e8eb39a08ec"></a> `cuda::std::is_convertible<const FromA&, ToA>::value` 必须等于 `convertible_constref_acc`。 [cccl@87686768 第 267 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L267)


<a id="gate-4d70314ad0cce2fc"></a> `cuda::std::is_convertible<const FromA&, ToA>::value` 必须等于 `convertible_constref_acc`。 [cccl@87686768 第 267 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L267)

<a id="gate-9a1f5f4c62ef6955"></a> `cuda::std::is_convertible<const FromA&, ToA>::value` 必须等于 `convertible_constref_acc`。 [cccl@87686768 第 266 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L266)

<a id="gate-9744402848433c1a"></a> `cuda::std::is_convertible<const typename FromA::data_handle_type&, typename ToA::data_handle_type>::value` 必须等于 `convertible_constref_handle`。 [cccl@87686768 第 269 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L269)


<a id="gate-300524d145860752"></a> `cuda::std::is_convertible<const typename FromA::data_handle_type&, typename ToA::data_handle_type>::value` 必须等于 `convertible_constref_handle`。 [cccl@87686768 第 269 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L269)

<a id="gate-220523fdd4012f8d"></a> `cuda::std::is_convertible<const typename FromA::data_handle_type&, typename ToA::data_handle_type>::value` 必须等于 `convertible_constref_handle`。 [cccl@87686768 第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L268)

<a id="gate-d340ce4cf34577fa"></a> `cuda::std::is_convertible<typename FromA::data_handle_type, typename ToA::data_handle_type>::value` 必须等于 `convertible_nonconst_handle`。 [cccl@87686768 第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L273)


<a id="gate-5c6a21ec57a77773"></a> `cuda::std::is_convertible<typename FromA::data_handle_type, typename ToA::data_handle_type>::value` 必须等于 `convertible_nonconst_handle`。 [cccl@87686768 第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L273)

<a id="gate-66789ba3a1c6b19a"></a> `cuda::std::is_convertible<typename FromA::data_handle_type, typename ToA::data_handle_type>::value` 必须等于 `convertible_nonconst_handle`。 [cccl@87686768 第 272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L272)

<a id="gate-adf440736fc4f5ed"></a> `cuda::std::is_convertible_v<FromA, ToA>` 必须等于 `convertible_nonconst_acc`。 [cccl@87686768 第 255 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L255)

<a id="gate-9dfb8d0c1d9cbce3"></a> `cuda::std::is_convertible_v<const FromA&, ToA>` 必须等于 `convertible_constref_acc`。 [cccl@87686768 第 254 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L254)

<a id="gate-57be3af031b73d59"></a> `cuda::std::is_convertible_v<const typename FromA::data_handle_type&, typename ToA::data_handle_type>` 必须等于 `convertible_constref_handle`。 [cccl@87686768 第 256 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L256)

<a id="gate-11a69d8e6a3718e7"></a> `cuda::std::is_convertible_v<typename FromA::data_handle_type, typename ToA::data_handle_type>` 必须等于 `convertible_nonconst_handle`。 [cccl@87686768 第 258 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L258)

## conversion.pass · `::test_conversion_impl`

<a id="gate-6b15e4498f1597e5"></a> `FromMDS`、`ToMDS` 必须不满足“可转换到后者”。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L116)


<a id="gate-bc8952a4b747da06"></a> `FromMDS`、`ToMDS` 必须不满足“可转换到后者”。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L116)

<a id="gate-331640106d06a38a"></a> `FromMDS`、`ToMDS` 必须不满足“可转换到后者”。 [cccl@87686768 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L115)

<a id="gate-3196463f67b848c7"></a> `FromMDS`、`ToMDS` 必须不满足“可转换到后者”。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/conversion.pass.cpp#L116)

## depthwise_fprop_pipelined · `DepthwiseFpropPipelined::operator()`

<a id="gate-6f49b3ebce1bd388"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L137)

## direct_convolution · `DirectConvolution`

<a id="gate-3dfac0e853fd9046"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@e8ecfad7 第 271 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/direct_convolution.h#L271)

## dispatch_policy · `MainloopSm100TmaUmmaWarpSpecializedImplicitGemm`

<a id="gate-d1e0c02c45461452"></a> `NumSpatialDimensions` 最小为 `1`。 [cutlass@e8ecfad7 第 130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L130)

<a id="gate-0560d3e60f8fc42d"></a> `NumSpatialDimensions` 最小为 `1`。 [hpc-ops@383b07ad 第 129 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L129)

## dispatch_policy · `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`

<a id="gate-f19e6bb26d73a4b8"></a> `NumSpatialDimensions` 最小为 `1`。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L80)

<a id="gate-b3e9626dcb4e0fb5"></a> `NumSpatialDimensions` 最小为 `1`。 [hpc-ops@383b07ad 第 80 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L80)

## floating_point.pass · `::test_fp_conversion_operator`

<a id="gate-cd47bf5b1d411259"></a> `cuda::std::__fp_is_explicit_conversion_v<T, Fp>` 必须等于 `!cuda::std::is_convertible_v<T, Fp>`。 [cccl@87686768 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/conversion_operators/floating_point.pass.cpp#L26)

<a id="gate-9169ce6ee493e2f4"></a> `cuda::std::__fp_is_implicit_conversion_v<T, Fp>` 必须等于 `cuda::std::is_convertible_v<T, Fp>`。 [cccl@87686768 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/conversion_operators/floating_point.pass.cpp#L25)

## integral.pass · `::test_int_conversion_operator`

<a id="gate-af8f308a1ee0e08d"></a> `T`、`Int` 必须满足“可转换到后者”。 [cccl@87686768 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/conversion_operators/integral.pass.cpp#L25)

## interleaved_numeric_conversion · `FastInterleavedAndBiasedNumericArrayConverter<bfloat16_t, uint4b_t, N>`

<a id="gate-83988044ea3a9ef9"></a> `N` 可被 `VEC_WIDTH` 整除。 [flashinfer@0cb2bc9b 第 365 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L365)

## interleaved_numeric_conversion · `FastInterleavedAndBiasedNumericArrayConverter<bfloat16_t, uint8_t, N>`

<a id="gate-30004dde3931b852"></a> `N` 可被 `VEC_WIDTH` 整除。 [flashinfer@0cb2bc9b 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L162)

## interleaved_numeric_conversion · `FastInterleavedAndBiasedNumericArrayConverter<half_t, uint4b_t, N>`

<a id="gate-0568afe1c2fcbf17"></a> `N` 可被 `VEC_WIDTH` 整除。 [flashinfer@0cb2bc9b 第 272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L272)

## interleaved_numeric_conversion · `FastInterleavedAndBiasedNumericArrayConverter<half_t, uint8_t, N>`

<a id="gate-f3ed037504c76599"></a> `N` 可被 `VEC_WIDTH` 整除。 [flashinfer@0cb2bc9b 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/interleaved_numeric_conversion.h#L79)

## numeric_conversion · `FastNumericArrayConverter<int8_t, float, N, Round>`

<a id="gate-b12b1adf7f5ff08a"></a> `N` 可被 `4` 整除。 [cutlass@e8ecfad7 第 7970 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7970)

<a id="gate-aae6ebe610d308f3"></a> `N` 可被 `4` 整除。 [hpc-ops@383b07ad 第 7951 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7951)

<a id="gate-d6aba2c959f6404d"></a> `N` 可被 `4` 整除。 [cutlass@147f5673 第 7020 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L7020)

## numeric_conversion · `NumericArrayConverter`

<a id="gate-06f4de74c044d375"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 856 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L856)

<a id="gate-8129b9b3fa4128bd"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 856 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L856)

<a id="gate-039e2d94df9873a1"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@147f5673 第 856 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L856)

## numeric_conversion · `NumericArrayConverter<T, T, N, Round, Transform>`

<a id="gate-224d82fd87289856"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 896 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L896)

<a id="gate-101527c18c29a635"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 896 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L896)

<a id="gate-56bb8890efcfad0f"></a> 以下任选一项：（`Transform`、`cutlass::transform::thread::UnaryTransform::Identity` 必须满足“类型相同”）；（`Transform`、`cutlass::transform::thread::UnaryTransform::Conjugate` 必须满足“类型相同”）。 [cutlass@147f5673 第 896 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L896)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-6c3e1a4e1ec1f434"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@e8ecfad7 第 7318 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7318)

<a id="gate-068741c83ea691a8"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [hpc-ops@383b07ad 第 7299 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7299)

<a id="gate-d6adf481cf6bc03b"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@147f5673 第 6368 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6368)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-9c14e474fd512377"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@e8ecfad7 第 7572 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7572)

<a id="gate-22c075c690c63f59"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [hpc-ops@383b07ad 第 7553 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7553)

<a id="gate-215d5381b29f88da"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@147f5673 第 6622 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6622)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-665b90fc861820f4"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@e8ecfad7 第 7452 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7452)

<a id="gate-1678a7a809f18ed9"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [hpc-ops@383b07ad 第 7433 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7433)

<a id="gate-b5be9af5e7b5a12e"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `8`。 [cutlass@147f5673 第 6502 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6502)

## numeric_conversion · `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>::PackedResultType packed_convert`

<a id="gate-98f74cfbf46e03de"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [cutlass@e8ecfad7 第 7700 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7700)

<a id="gate-b61ef127a507a508"></a> 当 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)` 生效时，`RegArray::kElements` 最大为 `4`。 [hpc-ops@383b07ad 第 7681 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7681)

[返回PORTABLE conv 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
