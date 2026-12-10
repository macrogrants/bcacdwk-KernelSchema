# PORTABLE primitives · 构建器与关联类型（4）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-fb9454aa65e12b"></a> **`TensorCopyDiagonalInFunc`**。

<a id="type-fb9454aa65e12b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1869)

<a id="type-cc6f02e3782661"></a> **`TensorCopyDiagonalInFunc`**。

<a id="type-cc6f02e3782661-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1998)

<a id="type-48ab9f13636e56"></a> **`TensorCopyDiagonalOutFunc`**。

<a id="type-48ab9f13636e56-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1976)

<a id="type-37038c776d343e"></a> **`TensorCopyDiagonalOutFunc`**。

<a id="type-37038c776d343e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L2105)

<a id="type-688a79c77f8c85"></a> **`TensorCxRSKx`**。

<a id="type-688a79c77f8c85-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L432)

<a id="type-66295e55caabab"></a> **`TensorFillDiagonalFunc`**。

<a id="type-66295e55caabab-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1048)

<a id="type-166602a89f0cd1"></a> **`TensorFillDiagonalFunc`**。

<a id="type-166602a89f0cd1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1204)

<a id="type-2b92a868a86046"></a> **`TensorFillDiagonalFunc`**。

<a id="type-2b92a868a86046-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1136)

<a id="type-b8922c005c640d"></a> **`TensorFillDiagonalFunc`**。

<a id="type-b8922c005c640d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1166)

<a id="type-a8974e9c795080"></a> **`TensorFillFunc`**。

<a id="type-a8974e9c795080-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L74)

<a id="type-2e52bd694ea0bd"></a> **`TensorFillFunc`**。

<a id="type-2e52bd694ea0bd-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L74)

<a id="type-8303bab60a9aad"></a> **`TensorFillGaussianFunc`**。

<a id="type-8303bab60a9aad-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L400)

<a id="type-13d4ce6a890a0e"></a> **`TensorFillGaussianFunc`**。

<a id="type-13d4ce6a890a0e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L400)

<a id="type-2c3393f88fd836"></a> **`TensorFillLinearFunc`**。

<a id="type-2c3393f88fd836-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1640)

<a id="type-e85dd0d8ed895c"></a> **`TensorFillLinearFunc`**。

<a id="type-e85dd0d8ed895c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1377)

<a id="type-32ec2fedaeaab1"></a> **`TensorFillLinearFunc`**。

<a id="type-32ec2fedaeaab1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1309)

<a id="type-e7a983bcffa620"></a> **`TensorFillLinearFunc`**。

<a id="type-e7a983bcffa620-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1758)

<a id="type-c13cb408b14ba8"></a> **`TensorFillPadDiagonalRandomUniformFunc`**。

<a id="type-c13cb408b14ba8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L977)

<a id="type-b9ef4e71d4f5b7"></a> **`TensorFillPadDiagonalRandomUniformFunc`**。

<a id="type-b9ef4e71d4f5b7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L909)

<a id="type-53fe1d4b696165"></a> **`TensorFillPartialFunc`**。

<a id="type-53fe1d4b696165-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1127)

<a id="type-de34003766a0ea"></a> **`TensorFillPartialFunc`**。

<a id="type-de34003766a0ea-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1245)

<a id="type-311e388846c412"></a> **`TensorFillRandomGaussianFunc`**。

<a id="type-311e388846c412-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L313)

<a id="type-5f7582d6cec6f3"></a> **`TensorFillRandomGaussianFunc`**。

<a id="type-5f7582d6cec6f3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L313)

<a id="type-3e5f0c5060d6c0"></a> **`TensorFillRandomSparseMetaFunc`**。

<a id="type-3e5f0c5060d6c0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L928)

<a id="type-f945f6638740dc"></a> **`TensorFillRandomSparseMetaFunc`**。

<a id="type-f945f6638740dc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1639)

<a id="type-7db391747cccad"></a> **`TensorFillRandomSparseMetaFunc`**。

<a id="type-7db391747cccad-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1571)

<a id="type-cb14375dcd2613"></a> **`TensorFillRandomSparseMetaFunc`**。

<a id="type-cb14375dcd2613-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1046)

<a id="type-8f9281ee7820c8"></a> **`TensorFillRandomUniformFunc`**。

<a id="type-8f9281ee7820c8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L704)

<a id="type-0a05b2b11b121e"></a> **`TensorFillRandomUniformFunc`**。

<a id="type-0a05b2b11b121e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L897)

<a id="type-d2fddc73e9c506"></a> **`TensorFillRandomUniformFunc`**。

<a id="type-d2fddc73e9c506-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L829)

<a id="type-8503f8a0745729"></a> **`TensorFillRandomUniformFunc`**。

<a id="type-8503f8a0745729-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L810)

<a id="type-1149e2a760c58b"></a> **`TensorFillSymmetricGaussianFunc`**。

<a id="type-1149e2a760c58b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L434)

<a id="type-2dcdfa5474541b"></a> **`TensorFillSymmetricGaussianFunc`**。

<a id="type-2dcdfa5474541b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L434)

<a id="type-0205486c90ffe6"></a> **`TensorFillSymmetricRandomUniformFunc`**。

<a id="type-0205486c90ffe6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L932)

<a id="type-79d08f3ca6d346"></a> **`TensorFillSymmetricRandomUniformFunc`**。

<a id="type-79d08f3ca6d346-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L864)

<a id="type-2718f1a82441df"></a> **`TensorNCHW`**。

<a id="type-2718f1a82441df-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L238)

<a id="type-f61c5ba14642b1"></a> **`TensorNCxHWx`**。

<a id="type-f61c5ba14642b1-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L323)

<a id="type-40b6549903bcb4"></a> **`TensorNDHWC`**。

<a id="type-40b6549903bcb4-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L545)

<a id="type-d322a485bd0694"></a> **`TensorNHWC`**。

<a id="type-d322a485bd0694-c1999e"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor.h#L91)

<a id="type-75b4d07e93eb01"></a> **`TensorReLuFunc`**。

<a id="type-75b4d07e93eb01-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_relu.h#L63)

<a id="type-146ed37e5c0458"></a> **`TensorRef`**。

<a id="type-146ed37e5c0458-567cbd"></a> 张量引用将元素 `platform::remove_const<Element>::type const` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref.h#L183)

<a id="type-146ed37e5c0458-8a4292"></a> 张量引用将元素 `platform::remove_const<Element>::type` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref.h#L188)

<a id="type-82be6426ed3868"></a> **`TensorRefPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorRef<Element, Layout> ref_imag`**。

<a id="type-82be6426ed3868-6904f9"></a> 元素或操作数表示 `ComplexElement` 在此特化采用 `complex<Element>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref_planar_complex.h#L108)

<a id="type-82be6426ed3868-a16739"></a> 所引用的元素和地址布局 `ConstTensorRef` 在此特化采用 `TensorRefPlanarComplex< typename platform::remove_const<Element>::type const, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref_planar_complex.h#L135)

<a id="type-82be6426ed3868-8e478f"></a> 所引用的元素和地址布局 `NonConstTensorRef` 在此特化采用 `TensorRefPlanarComplex< typename platform::remove_const<Element>::type, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref_planar_complex.h#L140)

<a id="type-3309848862bee5"></a> **`TensorUpdateDiagonalFunc`**。

<a id="type-3309848862bee5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1422)

<a id="type-d1d11996b732f8"></a> **`TensorUpdateDiagonalFunc`**。

<a id="type-d1d11996b732f8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1540)

<a id="type-a41a5cce00e0a7"></a> **`TensorUpdateOffDiagonalFunc`**。

<a id="type-a41a5cce00e0a7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1531)

<a id="type-11bc97ebcc8377"></a> **`TensorUpdateOffDiagonalFunc`**。

<a id="type-11bc97ebcc8377-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1307)

<a id="type-8d237438124e26"></a> **`TensorUpdateOffDiagonalFunc`**。

<a id="type-8d237438124e26-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1239)

<a id="type-ec6bee2c720902"></a> **`TensorUpdateOffDiagonalFunc`**。

<a id="type-ec6bee2c720902-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1649)

<a id="type-5be1b936b12df9"></a> **`TensorView`**。

<a id="type-5be1b936b12df9-7283ef"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `Base`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view.h#L75)

<a id="type-5be1b936b12df9-567cbd"></a> 张量引用将元素 `platform::remove_const<Element>::type const` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view.h#L99)

<a id="type-5be1b936b12df9-8a4292"></a> 张量引用将元素 `platform::remove_const<Element>::type` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view.h#L104)

<a id="type-e855cb99111890"></a> **`TensorViewPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorView<Element, Layout> view_imag`**。

<a id="type-e855cb99111890-7283ef"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `Base`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view_planar_complex.h#L76)

<a id="type-e855cb99111890-df735b"></a> 张量视图 `ConstTensorView` 在此特化采用 `TensorViewPlanarComplex< typename platform::remove_const<Element>::type const, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view_planar_complex.h#L100)

<a id="type-e855cb99111890-68b489"></a> 张量视图 `NonConstTensorView` 在此特化采用 `TensorViewPlanarComplex< typename platform::remove_const<Element>::type, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_view_planar_complex.h#L105)

<a id="type-66cbe6b8d31e46"></a> **`Testbed`**。

<a id="type-66cbe6b8d31e46-51e65f"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::thread::Mma< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/testbed.h#L156)

<a id="type-5b5e6db1b26ec8"></a> **`TestbedGemvFp4SFDBase`**。

<a id="type-5b5e6db1b26ec8-ec9ab3"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<kVectorSize, kIsKMajorSFD ? UMMA::Major::K : UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L181)

<a id="type-5b5e6db1b26ec8-00c77d"></a> 缩放表示 `Sm100BlockScaledInputConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<kVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L189)

<a id="type-41acd404dc1187"></a> **`TestbedGemvFp4SFDBase::initialize`**。

<a id="type-41acd404dc1187-3088fb"></a> `ProblemShapeType` 的形状在该实例绑定为 `Shape<int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L235)

<a id="type-5b5cdd721085fb"></a> **`TestbedGemvFp4SFDBase::run_reference`**。

<a id="type-5b5cdd721085fb-3088fb"></a> `ProblemShapeType` 的形状在该实例绑定为 `Shape<int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L361)

<a id="type-8e65aedce0b7ca"></a> **`Testbed_reduce_device`**。

<a id="type-8e65aedce0b7ca-4a8e46"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/thread/testbed.h#L159)

<a id="type-143cd808453584"></a> **`TransformUniversalAdapter`**。

<a id="type-143cd808453584-209cd0"></a> 最终 kernel 类型 `TransformKernel` 在此特化采用 `GetUnderlyingKernel_t<TransformKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/device/transform_universal_adapter.hpp#L62)

<a id="type-74e8ccd3f1ea83"></a> **`TransposePitchLinearThreadMap`**。

<a id="type-74e8ccd3f1ea83-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L502)

<a id="type-74e8ccd3f1ea83-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L525)

<a id="type-b84d4a8f67d8c0"></a> **`TransposePitchLinearThreadMap2DThreadTile`**。

<a id="type-b84d4a8f67d8c0-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L891)

<a id="type-eb0e0ea0d9064b"></a> **`TransposePitchLinearThreadMapSimt`**。

<a id="type-eb0e0ea0d9064b-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L604)

<a id="type-9ed1dc50b2406f"></a> **`TwoTypes`**。

<a id="type-9ed1dc50b2406f-607605"></a> 元素表示 `element_type` 在此特化采用 `U`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.assoc.types/readable.traits/indirectly_readable_traits.compile.pass.cpp#L90)

<a id="type-80789adaf18312"></a> **`ValueIterator`**。

<a id="type-80789adaf18312-26711d"></a> 最终 kernel 类型 `KernelArgumentVector` 在此特化采用 `std::vector<std::unique_ptr<KernelArgument>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/problem_space.h#L229)

<a id="type-c4aab753621765"></a> **`VectorFragmentIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, ElementsPerAccess>`**。

<a id="type-c4aab753621765-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/warp/vector_fragment_iterator.h#L100)

<a id="type-c4aab753621765-65ca7d"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<InstructionShape::kM / kRowsPerIteration, Shape::kContiguous / kElementsPerIteration>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/warp/vector_fragment_iterator.h#L115)

<a id="type-c4aab753621765-92dfe0"></a> 每线程片段类型 `ThreadblockFragment` 在此特化采用 `Array<Element, Shape::kContiguous >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/warp/vector_fragment_iterator.h#L129)

<a id="type-5f16f360754e09"></a> **`VectorFragmentIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, ElementsPerAccess>`**。

<a id="type-5f16f360754e09-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/warp/vector_fragment_iterator.h#L217)

<a id="type-edfbb3998a9cac"></a> **`ViewEngine`**。

<a id="type-edfbb3998a9cac-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L111)

<a id="type-7b1f1642824b0b"></a> **`ZipIterator`**。

<a id="type-7b1f1642824b0b-1d6cd4"></a> 元素表示 `element_type` 在此特化采用 `tuple<iter_element_t<Iters>...>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_zip.hpp#L49)

<a id="type-212f17ac7b226f"></a> **`ZipIterator`**。

<a id="type-212f17ac7b226f-1d6cd4"></a> 元素表示 `element_type` 在此特化采用 `tuple<iter_element_t<Iters>...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_zip.hpp#L49)

<a id="type-cf5a80e8212289"></a> **`_CCCL_TYPE_VISIBILITY_DEFAULT`**。

<a id="type-cf5a80e8212289-cfff03"></a> 元素表示 `element_type` 在此特化采用 `_Tp`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/pointer_traits.h#L144)

<a id="type-0a33d68c057bed"></a> **`__pointer_traits_impl<_Ptr, void_t<typename __pointer_traits_element_type<_Ptr>::type>>`**。

<a id="type-0a33d68c057bed-8b493d"></a> 元素表示 `element_type` 在此特化采用 `typename __pointer_traits_element_type<pointer>::type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__memory/pointer_traits.h#L118)

<a id="type-25adb84c5e0d01"></a> **`__restrict_accessor`**。条件 `编译分支 _CUDA___MDSPAN_RESTRICT_ACCESSOR_H`。

<a id="type-25adb84c5e0d01-a8c55d"></a> 元素表示 `__element_type` 在此特化采用 `::cuda::std::remove_pointer_t<__data_handle_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/restrict_accessor.h#L71)

<a id="type-f908aeb89176e0"></a> **`__shared_memory_accessor`**。条件 `编译分支 _CUDA___MDSPAN_SHARED_MEMORY_ACCESSOR_H`。

<a id="type-f908aeb89176e0-a8c55d"></a> 元素表示 `__element_type` 在此特化采用 `::cuda::std::remove_pointer_t<__data_handle_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__mdspan/shared_memory_accessor.h#L86)

<a id="type-f3203c286634cd"></a> **`__transposed_element_accessor::namespace`**。条件 `编译分支 _CUDA_STD___LINALG_TRANSPOSED_H`。

<a id="type-f3203c286634cd-53e4ce"></a> 元素表示 `__element_type` 在此特化采用 `_ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/transposed.h#L205)

<a id="type-2567d0162fe3fa"></a> **`__transposed_element_accessor<_ElementType, default_accessor<_ElementType>>::namespace`**。条件 `编译分支 _CUDA_STD___LINALG_TRANSPOSED_H`。

<a id="type-2567d0162fe3fa-53e4ce"></a> 元素表示 `__element_type` 在此特化采用 `_ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/transposed.h#L217)

<a id="type-f8c880197be2bb"></a> **`alignas`**。

<a id="type-f8c880197be2bb-9da8fa"></a> tile 的表示 `GemmOutRegTile` 在此特化采用 `Array2D<InputElem2, WarpAcc::rows * InstAcc::rows, WarpAcc::cols * exactDiv(InstAcc::cols, 2)>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L566)

<a id="type-122980012c0fa6"></a> **`aligned_accessor`**。条件 `编译分支 _CUDA_STD___MDSPAN_ALIGNED_ACCESSOR_H`。

<a id="type-122980012c0fa6-f6c4f5"></a> 元素表示 `element_type` 在此特化采用 `_ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__mdspan/aligned_accessor.h#L60)

<a id="type-27885f911b4474"></a> **`array`**。

<a id="type-27885f911b4474-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array.hpp#L44)

[返回PORTABLE primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
