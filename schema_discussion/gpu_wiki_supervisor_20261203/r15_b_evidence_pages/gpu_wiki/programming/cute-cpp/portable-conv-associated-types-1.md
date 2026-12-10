# PORTABLE conv · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-84aacef0e61a38"></a> **`ampere_tensorop_conv2dfprop`**。

<a id="type-84aacef0e61a38-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L235)

<a id="type-84aacef0e61a38-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L236)

<a id="type-84aacef0e61a38-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L237)

<a id="type-84aacef0e61a38-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L240)

<a id="type-84aacef0e61a38-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L241)

<a id="type-84aacef0e61a38-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L242)

<a id="type-84aacef0e61a38-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L245)

<a id="type-84aacef0e61a38-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/16_ampere_tensorop_conv2dfprop/ampere_tensorop_conv2dfprop.cu#L273)

<a id="type-63ca0d0b8cf62c"></a> **`depthwise_simt_conv2dfprop`**。

<a id="type-63ca0d0b8cf62c-ac2730"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L81)

<a id="type-63ca0d0b8cf62c-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L82)

<a id="type-63ca0d0b8cf62c-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L83)

<a id="type-63ca0d0b8cf62c-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L86)

<a id="type-63ca0d0b8cf62c-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L87)

<a id="type-63ca0d0b8cf62c-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L88)

<a id="type-63ca0d0b8cf62c-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L91)

<a id="type-63ca0d0b8cf62c-74e18f"></a> 坐标步长 `StrideShape` 在此特化采用 `MatrixShape<1, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L132)

<a id="type-f28ed84c7f2e14"></a> **`turing_tensorop_conv2dfprop`**。

<a id="type-f28ed84c7f2e14-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L149)

<a id="type-f28ed84c7f2e14-be1c6c"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L150)

<a id="type-f28ed84c7f2e14-909ea1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `int4b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L151)

<a id="type-f28ed84c7f2e14-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L154)

<a id="type-f28ed84c7f2e14-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L155)

<a id="type-f28ed84c7f2e14-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L156)

<a id="type-f28ed84c7f2e14-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L159)

<a id="type-f28ed84c7f2e14-faddcb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombinationClamp< ElementOutput, 8, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L180)

<a id="type-00936040589f0f"></a> **`quaternion_conv`**。

<a id="type-00936040589f0f-574de7"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L57)

<a id="type-00936040589f0f-503a25"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L58)

<a id="type-00936040589f0f-67113a"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L59)

<a id="type-00936040589f0f-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L62)

<a id="type-00936040589f0f-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L63)

<a id="type-00936040589f0f-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L64)

<a id="type-00936040589f0f-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L67)

<a id="type-00936040589f0f-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L91)

<a id="type-f9df12b1a8defc"></a> **`ampere_tensorop_group_conv`**。

<a id="type-f9df12b1a8defc-506a9d"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L72)

<a id="type-f9df12b1a8defc-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L73)

<a id="type-f9df12b1a8defc-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L74)

<a id="type-f9df12b1a8defc-9876bf"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L77)

<a id="type-f9df12b1a8defc-bb0af6"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L78)

<a id="type-f9df12b1a8defc-f0ab3e"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L79)

<a id="type-f9df12b1a8defc-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L82)

<a id="type-f9df12b1a8defc-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L103)

<a id="type-1123d9eaef6241"></a> **`34_transposed_conv2d`**。

<a id="type-1123d9eaef6241-ac2730"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L67)

<a id="type-1123d9eaef6241-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L68)

<a id="type-1123d9eaef6241-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L69)

<a id="type-1123d9eaef6241-ec7fae"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 `TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L73)

<a id="type-1123d9eaef6241-356694"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 `TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L74)

<a id="type-1123d9eaef6241-ddc101"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 `TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L75)

<a id="type-1123d9eaef6241-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L78)

<a id="type-1123d9eaef6241-7bbe8a"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementCompute, 128 / sizeof_bits<ElementCompute>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/34_transposed_conv2d/34_transposed_conv2d.cu#L102)

<a id="type-e7d26d41436f4c"></a> **`::test_managed_conversions`**。

<a id="type-e7d26d41436f4c-a7a0ca"></a> 单次访问类型 `HostOrDeviceAccessor` 在此特化采用 `Wrapper<cuda::std::default_accessor<float>>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L357)

<a id="type-e7d26d41436f4c-bd1e09"></a> 单次访问类型 `HostOrDeviceAccessorConst` 在此特化采用 `cuda::host_accessor<cuda::std::default_accessor<const float>>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L359)

<a id="type-2d672664d14dda"></a> **`AccessorA`**。

<a id="type-2d672664d14dda-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.conversion.pass.cpp#L29)

<a id="type-4f3330e075c797"></a> **`AccessorA`**。

<a id="type-4f3330e075c797-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L29)

<a id="type-6fef212422551e"></a> **`AccessorB`**。

<a id="type-6fef212422551e-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.conversion.pass.cpp#L63)

<a id="type-7556a5d5b0ef90"></a> **`AccessorB`**。

<a id="type-7556a5d5b0ef90-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L63)

<a id="type-b6fb62df4db068"></a> **`AccessorC`**。

<a id="type-b6fb62df4db068-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.conversion.pass.cpp#L108)

<a id="type-d383bc63600e30"></a> **`AccessorC`**。

<a id="type-d383bc63600e30-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L108)

<a id="type-1343d81996aa13"></a> **`AccessorD`**。

<a id="type-1343d81996aa13-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.conversion.pass.cpp#L144)

<a id="type-2ffaad588121a3"></a> **`AccessorD`**。

<a id="type-2ffaad588121a3-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L144)

<a id="type-2c4e7c0be1270b"></a> **`AmpereUnpredicatedFprop`**。

<a id="type-2c4e7c0be1270b-bdeac9"></a> tile 的表示 `Tiler_K` 在此特化采用 `decltype(min(K{}, _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L65)

<a id="type-2c4e7c0be1270b-750afd"></a> tile 的表示 `Tiler_C` 在此特化采用 `decltype(min(C{}, _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L66)

<a id="type-2c4e7c0be1270b-866688"></a> tile 的表示 `Tiler_N` 在此特化采用 `_4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L67)

<a id="type-2c4e7c0be1270b-e91be6"></a> tile 的表示 `TileM` 在此特化采用 `Tiler_K`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L68)

<a id="type-2c4e7c0be1270b-d91129"></a> `TileN` 的形状在该实例绑定为 `Shape<Tiler_N, Z, P, Q>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L69)

<a id="type-2c4e7c0be1270b-3a625e"></a> `TileK` 的形状在该实例绑定为 `Shape<Tiler_C,_1,_1,_1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L70)

<a id="type-2c4e7c0be1270b-43c527"></a> `TilerFlt` 的形状在该实例绑定为 `Shape<TileM, TileK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L72)

<a id="type-2c4e7c0be1270b-31184e"></a> `TilerAct` 的形状在该实例绑定为 `Shape<TileN, TileK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L73)

<a id="type-2c4e7c0be1270b-cb3531"></a> `TilerOut` 的形状在该实例绑定为 `Shape<TileM, TileN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L74)

<a id="type-2c4e7c0be1270b-cc4fe4"></a> `TileSizeM` 的编译期表示在该实例绑定为 `Int<size(TileM{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L76)

<a id="type-2c4e7c0be1270b-1567d5"></a> `TileSizeN` 的编译期表示在该实例绑定为 `Int<size(TileN{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L77)

<a id="type-2c4e7c0be1270b-4ce54d"></a> `TileSizeK` 的编译期表示在该实例绑定为 `Int<size(TileK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L78)

<a id="type-2c4e7c0be1270b-81d7cf"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_16x8x8_F32TF32TF32F32_TN>, Layout<Shape<_2,_2,_1>>, Tile<_32,_32,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L85)

<a id="type-2c4e7c0be1270b-d801bb"></a> 全局内存映射 `GmemLayoutFlt` 在此特化采用 `decltype(make_ordered_layout( Shape< K, Shape< C, T, R, S>>{}, tuple<_4, tuple<_0,_3,_2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L108)

<a id="type-2c4e7c0be1270b-f0d3f6"></a> 全局搬运的 tile 映射 `GmemTiledCopyFlt` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, ElementFlt>{}, Layout<Shape <_16, _8>, Stride< _8, _1>>{}, Layout<Shape < _1, _4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L115)

<a id="type-2c4e7c0be1270b-492125"></a> 共享内存映射 `SmemLayoutAtomFlt` 在此特化采用 `decltype( composition(Swizzle<1,2,3>{}, Layout<Shape <_8,Shape <_4, _2>>, Stride<_4,Stride<_1,_32>>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L128)

<a id="type-2c4e7c0be1270b-30f8c5"></a> 全局搬运的 tile 映射 `GmemTiledCopyAct` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, ElementAct>{}, Layout<Shape <_16, _8>, Stride< _8, _1>>{}, Layout<Shape < _1, _4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L141)

<a id="type-2c4e7c0be1270b-77669f"></a> 共享内存映射 `SmemLayoutAtomAct` 在此特化采用 `decltype( composition(Swizzle<1,2,3>{}, Layout<Shape <_8,Shape <_4, _2>>, Stride<_4,Stride<_1,_32>>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L154)

<a id="type-2c4e7c0be1270b-2f7105"></a> 全局搬运的 tile 映射 `GmemTiledCopyOut` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<UniversalCopy<uint128_t>, ElementAct>{}, Layout<Shape <_8, _16>, Stride<_1, _8>>{}, Layout<Shape <_4, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L165)

<a id="type-2c4e7c0be1270b-a526cd"></a> `SmemLayoutOut` 的坐标映射在该实例绑定为 `Layout<Shape<TileSizeM, TileSizeN>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L174)

<a id="type-4e02c978f8545b"></a> **`Conv2dDgradFilterIteratorOptimizedParams`**。

<a id="type-4e02c978f8545b-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L641)

<a id="type-c985180c70d945"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dStridedDgradFilterIteratorOptimizedParams`**。

<a id="type-c985180c70d945-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L698)

<a id="type-813a4af2da7582"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dWgradActivationIteratorOptimizedParams`**。

<a id="type-813a4af2da7582-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L816)

<a id="type-b4f70de1970472"></a> **`Conv2dDgradFilterIteratorOptimizedParams::Conv2dWgradOutputGradientIteratorOptimizedParams`**。

<a id="type-b4f70de1970472-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L763)

<a id="type-6e9c01855da22a"></a> **`Conv2dDgradFilterTileAccessIteratorAnalytic < Shape_, Element_, ThreadMap_, conv::StrideSupport::kStrided, AccessType_ >`**。

<a id="type-6e9c01855da22a-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_analytic.h#L98)

<a id="type-6e9c01855da22a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_analytic.h#L101)

<a id="type-afc759241feffc"></a> **`Conv2dDgradFilterTileAccessIteratorOptimized`**。

<a id="type-afc759241feffc-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_optimized.h#L99)

<a id="type-afc759241feffc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_dgrad_filter_tile_access_iterator_optimized.h#L102)

<a id="type-b0e01cb4d0a122"></a> **`Conv2dDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-b0e01cb4d0a122-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L514)

<a id="type-90c05e124e5cdf"></a> **`Conv2dDgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-90c05e124e5cdf-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_analytic.h#L96)

<a id="type-90c05e124e5cdf-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_analytic.h#L99)

<a id="type-2e763ccdcf9c83"></a> **`Conv2dDgradOutputGradientTileAccessIteratorAnalyticParams`**。

<a id="type-2e763ccdcf9c83-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L131)

<a id="type-f415848117b1d1"></a> **`Conv2dDgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-f415848117b1d1-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_optimized.h#L100)

<a id="type-f415848117b1d1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_dgrad_output_gradient_tile_access_iterator_optimized.h#L103)

<a id="type-c6a84bd49fdaa5"></a> **`Conv2dFpropActivationIteratorOptimizedParams`**。

<a id="type-c6a84bd49fdaa5-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L222)

<a id="type-3a6161efbb3eb5"></a> **`Conv2dFpropActivationIteratorOptimizedParams<layout::TensorNCxHWx<Interleaved_>>`**。

<a id="type-3a6161efbb3eb5-349e41"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<kInterleaved>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L315)

<a id="type-66719a8139a410"></a> **`Conv2dFpropActivationTileAccessIteratorAnalytic`**。

<a id="type-66719a8139a410-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_analytic.h#L86)

<a id="type-cc4493c81537c0"></a> **`Conv2dFpropActivationTileAccessIteratorFewChannels::set_iteration_index`**。

<a id="type-cc4493c81537c0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_few_channels.h#L85)

<a id="type-cd1c930aeec40e"></a> **`Conv2dFpropActivationTileAccessIteratorFixedChannels::set_iteration_index`**。

<a id="type-cd1c930aeec40e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_fixed_channels.h#L85)

<a id="type-068a5608faaf91"></a> **`Conv2dFpropActivationTileAccessIteratorOptimized`**。

<a id="type-068a5608faaf91-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_fprop_activation_tile_access_iterator_optimized.h#L85)

<a id="type-7b13fb030cbdbf"></a> **`Conv2dFpropFilterIteratorOptimizedParams<layout::TensorCxRSKx<Interleaved_>>`**。

<a id="type-7b13fb030cbdbf-64e98b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCxRSKx<kInterleaved>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L456)

<a id="type-f75911cbae8bd5"></a> **`Conv2dFpropFilterIteratorOptimizedParams<layout::TensorNHWC>`**。

<a id="type-f75911cbae8bd5-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L383)

<a id="type-eacaa9ae4629b0"></a> **`Conv2dFpropFilterTileAccessIteratorAnalytic`**。

<a id="type-eacaa9ae4629b0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_analytic.h#L85)

<a id="type-f2469a9112f3ea"></a> **`Conv2dFpropFilterTileAccessIteratorFewChannels`**。

<a id="type-f2469a9112f3ea-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_few_channels.h#L83)

<a id="type-d62d87aa249c1e"></a> **`Conv2dFpropFilterTileAccessIteratorFixedChannels`**。

<a id="type-d62d87aa249c1e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_fixed_channels.h#L83)

<a id="type-a8572ab3e1b18c"></a> **`Conv2dFpropFilterTileAccessIteratorOptimized`**。

<a id="type-a8572ab3e1b18c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_fprop_filter_tile_access_iterator_optimized.h#L85)

<a id="type-69b306efe3ca5a"></a> **`Conv2dStridedDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-69b306efe3ca5a-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_params.h#L583)

<a id="type-fd1ba61b975119"></a> **`Conv2dWgradActivationTileAccessIteratorAnalytic::valid`**。

<a id="type-fd1ba61b975119-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_analytic.h#L78)

<a id="type-fd1ba61b975119-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_analytic.h#L81)

<a id="type-1edf1f71180512"></a> **`Conv2dWgradActivationTileAccessIteratorOptimized`**。

<a id="type-1edf1f71180512-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_optimized.h#L77)

<a id="type-1edf1f71180512-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_wgrad_activation_tile_access_iterator_optimized.h#L80)

<a id="type-36a021697869cb"></a> **`Conv2dWgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-36a021697869cb-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_analytic.h#L78)

<a id="type-36a021697869cb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_analytic.h#L81)

<a id="type-6ba2182574ab8b"></a> **`Conv2dWgradOutputGradientTileAccessIteratorOptimized::advance`**。

<a id="type-6ba2182574ab8b-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_optimized.h#L77)

<a id="type-6ba2182574ab8b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv2d_wgrad_output_gradient_tile_access_iterator_optimized.h#L80)

<a id="type-24654d24edefaf"></a> **`Conv3dDgradFilterIteratorOptimizedParams`**。

<a id="type-24654d24edefaf-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_params.h#L314)

<a id="type-9fb7e79c326378"></a> **`Conv3dDgradFilterIteratorOptimizedParams::Conv3dWgradActivationIteratorOptimizedParams`**。

<a id="type-9fb7e79c326378-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_params.h#L436)

<a id="type-59d982521ecf13"></a> **`Conv3dDgradFilterIteratorOptimizedParams::Conv3dWgradOutputGradientIteratorOptimizedParams`**。

<a id="type-59d982521ecf13-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_params.h#L367)

<a id="type-bbe4adcb1acbcc"></a> **`Conv3dDgradFilterTileAccessIteratorAnalytic::can_implement`**。

<a id="type-bbe4adcb1acbcc-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_analytic.h#L77)

<a id="type-bbe4adcb1acbcc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_analytic.h#L80)

<a id="type-92bae163380124"></a> **`Conv3dDgradFilterTileAccessIteratorOptimized`**。

<a id="type-92bae163380124-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_optimized.h#L80)

<a id="type-92bae163380124-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_filter_tile_access_iterator_optimized.h#L83)

<a id="type-43ff095aa21b21"></a> **`Conv3dDgradOutputGradientIteratorOptimizedParams`**。

<a id="type-43ff095aa21b21-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_params.h#L239)

<a id="type-997792e00822ce"></a> **`Conv3dDgradOutputGradientTileAccessIteratorAnalytic < Shape_, Element_, ThreadMap_, conv::StrideSupport::kStrided >::get`**。

<a id="type-997792e00822ce-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_analytic.h#L91)

<a id="type-997792e00822ce-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_analytic.h#L94)

<a id="type-95ac0476b108ac"></a> **`Conv3dDgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-95ac0476b108ac-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L83)

<a id="type-95ac0476b108ac-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_dgrad_output_gradient_tile_access_iterator_optimized.h#L87)

<a id="type-bc247f5e926aee"></a> **`Conv3dFpropActivationIteratorOptimizedParams<layout::TensorNDHWC>`**。

<a id="type-bc247f5e926aee-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_params.h#L96)

<a id="type-e2459876f6b340"></a> **`Conv3dFpropActivationTileAccessIteratorAnalytic`**。

<a id="type-e2459876f6b340-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_analytic.h#L79)

<a id="type-e2459876f6b340-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_analytic.h#L83)

<a id="type-9c85dd56d14bf1"></a> **`Conv3dFpropActivationTileAccessIteratorOptimized`**。

<a id="type-9c85dd56d14bf1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_fprop_activation_tile_access_iterator_optimized.h#L84)

<a id="type-d0256533bb70c8"></a> **`Conv3dFpropFilterIteratorOptimizedParams<layout::TensorNDHWC>`**。

<a id="type-d0256533bb70c8-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_params.h#L182)

<a id="type-6bd3abc65bc95d"></a> **`Conv3dFpropFilterTileAccessIteratorAnalytic`**。

<a id="type-6bd3abc65bc95d-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_analytic.h#L79)

<a id="type-6bd3abc65bc95d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_analytic.h#L82)

<a id="type-368107053188c4"></a> **`Conv3dFpropFilterTileAccessIteratorOptimized`**。

<a id="type-368107053188c4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_fprop_filter_tile_access_iterator_optimized.h#L84)

<a id="type-d65069a21edf2f"></a> **`Conv3dWgradActivationTileAccessIteratorAnalytic`**。

<a id="type-d65069a21edf2f-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_analytic.h#L76)

<a id="type-d65069a21edf2f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_analytic.h#L79)

<a id="type-b8e8bc398f44fc"></a> **`Conv3dWgradActivationTileAccessIteratorOptimized::get`**。

<a id="type-b8e8bc398f44fc-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_optimized.h#L77)

<a id="type-b8e8bc398f44fc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_wgrad_activation_tile_access_iterator_optimized.h#L80)

<a id="type-fdbb1f4bd296e1"></a> **`Conv3dWgradOutputGradientTileAccessIteratorAnalytic`**。

<a id="type-fdbb1f4bd296e1-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_analytic.h#L76)

<a id="type-fdbb1f4bd296e1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_analytic.h#L79)

<a id="type-045cb29e80359b"></a> **`Conv3dWgradOutputGradientTileAccessIteratorOptimized`**。

<a id="type-045cb29e80359b-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_optimized.h#L77)

<a id="type-045cb29e80359b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/conv3d_wgrad_output_gradient_tile_access_iterator_optimized.h#L80)

<a id="type-c65b9dc1b6d74b"></a> **`ConvProblemShape`**。

<a id="type-c65b9dc1b6d74b-a2acf5"></a> 坐标步长 `TensorStride` 在此特化采用 `array<int64_t, RankT>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/convnd_problem_shape.hpp#L71)

<a id="type-c65b9dc1b6d74b-c8f39f"></a> 坐标步长 `TraversalStride` 在此特化采用 `SpatialExtent`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/convnd_problem_shape.hpp#L73)

<a id="type-048f63de9d76a8"></a> **`ConvTestbed`**。

<a id="type-048f63de9d76a8-e2e246"></a> 元素或操作数表示 `ElementC` 在此特化采用 `conditional_t<is_void_v<typename Conv::ConvKernel::ElementC>, typename Conv::ConvKernel::ElementD, typename Conv::ConvKernel::ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L145)

<a id="type-50b36b38d5b0e0"></a> **`ConvTestbed::transform_shape_and_stride_with_groups`**。

<a id="type-50b36b38d5b0e0-bcdfc7"></a> 坐标步长 `TensorStride` 在此特化采用 `array<int64_t, NumSpatialDimensions + 3>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L265)

<a id="type-f0a242ecf018d5"></a> **`ConvUniversalAdapter`**。

<a id="type-f0a242ecf018d5-06fc1f"></a> 最终 kernel 类型 `ConvKernel` 在此特化采用 `GetUnderlyingKernel_t<ConvKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L64)

<a id="type-f0a242ecf018d5-ed2fd1"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename ConvKernel::DispatchPolicy::ClusterShape{}), size<1>(typename ConvKernel::DispatchPolicy::ClusterShape{}), size<2>(typename ConvKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L94)

<a id="type-f0a242ecf018d5-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L100)

<a id="type-f0a242ecf018d5-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/conv_universal_adapter.hpp#L115)

<a id="type-85ef76c5cd657e"></a> **`ConvUniversalAdapter`**。

<a id="type-85ef76c5cd657e-06fc1f"></a> 最终 kernel 类型 `ConvKernel` 在此特化采用 `GetUnderlyingKernel_t<ConvKernel_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L64)

<a id="type-85ef76c5cd657e-ed2fd1"></a> `ClusterShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename ConvKernel::DispatchPolicy::ClusterShape{}), size<1>(typename ConvKernel::DispatchPolicy::ClusterShape{}), size<2>(typename ConvKernel::DispatchPolicy::ClusterShape{})>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L94)

<a id="type-85ef76c5cd657e-1493f4"></a> `InstructionShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< size<0>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<1>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{}), size<2>(typename CollectiveMainloop::TiledMma::AtomShape_MNK{})>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L100)

<a id="type-85ef76c5cd657e-5d419e"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<WarpsInMmaM, WarpsInMmaN, 1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/device/conv_universal_adapter.hpp#L115)

<a id="type-d40495d197795a"></a> **`DefaultConv2dDgrad`**。

<a id="type-d40495d197795a-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L137)

<a id="type-d40495d197795a-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L151)

<a id="type-d40495d197795a-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L165)

<a id="type-d40495d197795a-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L174)

<a id="type-d40495d197795a-065bf7"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionStridedDgrad< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L198)

<a id="type-d40495d197795a-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L292)

<a id="type-d40495d197795a-f713a8"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogueStridedDgrad< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L306)

<a id="type-d40495d197795a-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L428)

<a id="type-d40495d197795a-44db90"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L437)

<a id="type-d40495d197795a-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L545)

<a id="type-d40495d197795a-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1117)

<a id="type-d40495d197795a-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1134)

<a id="type-d40495d197795a-9d22bc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimtStridedDgrad< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_dgrad.h#L1243)

<a id="type-feb9bad1e7db8d"></a> **`DefaultConv2dFprop`**。

<a id="type-feb9bad1e7db8d-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L142)

<a id="type-feb9bad1e7db8d-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L155)

<a id="type-feb9bad1e7db8d-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L168)

<a id="type-feb9bad1e7db8d-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L177)

<a id="type-feb9bad1e7db8d-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L192)

<a id="type-feb9bad1e7db8d-735d02"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L201)

<a id="type-feb9bad1e7db8d-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L417)

<a id="type-feb9bad1e7db8d-176993"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `SmemThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L750)

<a id="type-feb9bad1e7db8d-3873e9"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `SmemThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L766)

<a id="type-feb9bad1e7db8d-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L915)

<a id="type-feb9bad1e7db8d-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop.h#L1613)

<a id="type-76b2fe0a03dca9"></a> **`DefaultConv2dFpropFusion`**。

<a id="type-76b2fe0a03dca9-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L136)

<a id="type-76b2fe0a03dca9-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L147)

<a id="type-76b2fe0a03dca9-237ae1"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L158)

<a id="type-76b2fe0a03dca9-44f990"></a> 访问器类型与遍历方向 `SmemIteratorScaleBias` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L163)

<a id="type-76b2fe0a03dca9-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L169)

<a id="type-76b2fe0a03dca9-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L199)

<a id="type-76b2fe0a03dca9-fcddce"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_fusion.h#L208)

<a id="type-bb1de4c2143f44"></a> **`DefaultConv2dFpropWithAbsMax`**。

<a id="type-bb1de4c2143f44-1b2fc8"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithAbsMax< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_with_absmax.h#L113)

<a id="type-1cde50e067614a"></a> **`DefaultConv2dFpropWithBroadcast`**。

<a id="type-1cde50e067614a-4a2a99"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithFusedEpilogue< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_with_broadcast.h#L116)

<a id="type-c3123f0a03014e"></a> **`DefaultConv2dFpropWithReduction`**。

<a id="type-c3123f0a03014e-4a2a99"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithFusedEpilogue< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_fprop_with_reduction.h#L116)

<a id="type-98fe7c17c57b2b"></a> **`DefaultConv2dGroupFprop`**。

<a id="type-98fe7c17c57b2b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L152)

<a id="type-98fe7c17c57b2b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L166)

<a id="type-98fe7c17c57b2b-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L180)

<a id="type-98fe7c17c57b2b-9c1995"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmMultistage< ThreadblockShape, IteratorA, SmemIteratorA, arch::CacheOperation::Always, IteratorB, SmemIteratorB, CacheOpB, MmaPolicy, Stages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L189)

<a id="type-98fe7c17c57b2b-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L204)

<a id="type-98fe7c17c57b2b-0eb1ef"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, GroupMode >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L213)

<a id="type-98fe7c17c57b2b-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L322)

<a id="type-98fe7c17c57b2b-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L336)

<a id="type-98fe7c17c57b2b-fcbde0"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, GroupMode::kSingleGroup >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_group_fprop.h#L476)

<a id="type-14e1ee0c06a6c7"></a> **`DefaultConv2dWgrad`**。

<a id="type-14e1ee0c06a6c7-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L142)

<a id="type-14e1ee0c06a6c7-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L155)

<a id="type-14e1ee0c06a6c7-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L168)

<a id="type-14e1ee0c06a6c7-63abcc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L187)

<a id="type-14e1ee0c06a6c7-953454"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L196)

<a id="type-14e1ee0c06a6c7-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L292)

<a id="type-14e1ee0c06a6c7-a4e53c"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, kPartitionsK, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L306)

<a id="type-14e1ee0c06a6c7-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L637)

<a id="type-14e1ee0c06a6c7-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad.h#L654)

<a id="type-28b1f2f5f5c446"></a> **`DefaultConv2dWgradFusion`**。

<a id="type-28b1f2f5f5c446-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L138)

<a id="type-28b1f2f5f5c446-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L149)

<a id="type-28b1f2f5f5c446-74224c"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorIterator< MatrixShape<1, WarpShape::kN>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L160)

<a id="type-28b1f2f5f5c446-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L167)

<a id="type-28b1f2f5f5c446-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L185)

<a id="type-28b1f2f5f5c446-47d9e7"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L194)

[返回PORTABLE conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
