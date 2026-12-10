# PORTABLE collective · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## collective · `deduce_mixed_width_dtype`

<a id="gate-0b6d50dc673ae31b"></a> 同时满足：（`I` 最小为 `0u`）；（`I` 最大为 `2u`）。 [cutlass@e8ecfad7 第 46 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective.hpp#L46)

<a id="gate-af89dc50f480557d"></a> 同时满足：（`I` 最小为 `0u`）；（`I` 最大为 `2u`）。 [cutlass@f3fde583 第 46 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective.hpp#L46)

<a id="gate-51ecd9bf5f2266ed"></a> 同时满足：（`I` 最小为 `0u`）；（`I` 最大为 `2u`）。 [cutlass@df18f5e4 第 46 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective.hpp#L46)

## collective_builder · `CollectiveBuilder`

<a id="gate-d921937f5161ab6c"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 83 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/collective_builder.hpp#L83)

<a id="gate-2434555d6517d6fa"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 83 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/collective_builder.hpp#L83)

<a id="gate-1356c7afd3d6bd96"></a> `ElementA 的字节数` 必须等于 `0`。 [cute-gemm@37f3a01e 第 72 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/collective_builder.hpp#L72)

## collective_builder_decl · `CollectiveBuilder`

<a id="gate-b810c2b68873dcb2"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@e8ecfad7 第 94 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/collective_builder_decl.hpp#L94)

<a id="gate-c80f346c65825b88"></a> `ElementA 的字节数` 必须等于 `0`。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/collective_builder_decl.hpp#L94)

## collective_builder_gated · `CollectiveBuilderGated`

<a id="gate-2336b9eaef5653a1"></a> `ElementA 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 32 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/collective_builder_gated.hpp#L32)

## collective_builder_interleaved · `CollectiveBuilderInterleaved`

<a id="gate-e132e90dfeeb4737"></a> `ElementA 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 31 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/collective_builder_interleaved.hpp#L31)

## collective_builder_mixed_input · `CollectiveBuilderMixedInput`

<a id="gate-a757a3e263c5c661"></a> `ElementA 的字节数` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 31 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/collective_builder_mixed_input.hpp#L31)

## collective_mma · `CollectiveMma`

<a id="gate-4ee9b7661b1ad3f7"></a> 进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 59 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/collective_mma.hpp#L59)

## detail · `::sm90_dispatch_policy_to_stride_A`

<a id="gate-6089856a3503c483"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/detail.hpp#L63)

<a id="gate-688581c9d3aba1b0"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1 &#124;&#124; DispatchPolicy::NumSpatialDimensions == 2 &#124;&#124; DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 75 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/detail.hpp#L75)

<a id="gate-70d7b909c5c70e2b"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kDgrad)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/detail.hpp#L96)

<a id="gate-1f0c6cea73240a5e"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kDgrad)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/detail.hpp#L100)

<a id="gate-b4faa49c0e276821"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 63 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/detail.hpp#L63)

<a id="gate-5609cde5d6c00686"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1 &#124;&#124; DispatchPolicy::NumSpatialDimensions == 2 &#124;&#124; DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 75 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/detail.hpp#L75)

<a id="gate-3487c0746e733d7c"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kDgrad)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/detail.hpp#L96)

<a id="gate-51baf093ec2590a3"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kDgrad)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/detail.hpp#L100)

## detail · `::sm90_dispatch_policy_to_stride_B`

<a id="gate-5684cb0eaca82d65"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 123 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/detail.hpp#L123)

<a id="gate-4c26fc387f8be19f"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/detail.hpp#L144)

<a id="gate-9a59b1ec8c03007c"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kDgrad)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/detail.hpp#L162)

<a id="gate-bae1257411799dd4"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kDgrad)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/detail.hpp#L166)

<a id="gate-f242f12ae2cb11cc"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 123 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/detail.hpp#L123)

<a id="gate-80716b8db6bcdd6b"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/detail.hpp#L144)

<a id="gate-a9394c0b48a595a8"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kDgrad)，条件分支 (DispatchPolicy::NumSpatialDimensions == 1)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 2)，前项的 else 分支，条件分支 (DispatchPolicy::NumSpatialDimensions == 3)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/detail.hpp#L162)

<a id="gate-208e3b422158fa68"></a> 当 `条件分支 (DispatchPolicy::ConvOp == conv::Operator::kFprop)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kWgrad)，前项的 else 分支，条件分支 (DispatchPolicy::ConvOp == conv::Operator::kDgrad)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/detail.hpp#L166)

## fp8_accumulation · `GmmaFP8Accumulation`

<a id="gate-d1442f2e92056b5d"></a> `TensorAccum` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 56 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L56)

<a id="gate-05112100109b9e70"></a> `TensorAccum` 必须满足寄存器存储条件。 [cutlass@71275920 第 56 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L56)

<a id="gate-aaa733fcc424a61d"></a> `LayoutAccum` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 55 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L55)

<a id="gate-af0ced53b3beab51"></a> `LayoutAccum` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 55 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L55)

## fp8_accumulation · `GmmaFP8Accumulation::operator()`

<a id="gate-e8cadeefed5dc6e4"></a> `TensorAccum` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 55 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/fp8_accumulation.hpp#L55)

<a id="gate-2ce9bcb59680043b"></a> `TensorAccum` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 56 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L56)

<a id="gate-7dd46bd6ec567806"></a> `TensorAccum` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 56 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L56)

<a id="gate-16a5b4e7e8497d1c"></a> `LayoutAccum` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 54 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/fp8_accumulation.hpp#L54)

<a id="gate-1ed0ba29fe300a8a"></a> `LayoutAccum` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 55 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L55)

<a id="gate-38b85bc72e5292cc"></a> `LayoutAccum` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 55 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L55)

## fp8_accumulation · `GmmaFP8Accumulation::promote_core`

<a id="gate-3d25cc8c9d74ac78"></a> `size(accum_)` 必须等于 `size(accum_temp_)`。 [cutlass@e8ecfad7 第 70 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L70)

<a id="gate-326325696e911dfc"></a> `size(accum_)` 必须等于 `size(accum_temp_)`。 [cutlass@71275920 第 70 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L70)

## fp8_accumulation · `GmmaFP8Accumulation::scale_core`

<a id="gate-ec906fc54b0ccdc9"></a> `LayoutAccum{}.shape()` 必须等于 `LayoutScaleA{}.shape()`。 [cutlass@f3fde583 第 119 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L119)

<a id="gate-003e1a87b31cb24b"></a> `LayoutAccum{}.shape()` 必须等于 `LayoutScaleA{}.shape()`。 [cutlass@df18f5e4 第 121 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L121)

<a id="gate-88f44bb494a08ecf"></a> `LayoutAccum{}.shape()` 必须等于 `LayoutScaleB{}.shape()`。 [cutlass@f3fde583 第 120 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L120)

<a id="gate-0b9ee1dac28bb517"></a> `LayoutAccum{}.shape()` 必须等于 `LayoutScaleB{}.shape()`。 [cutlass@df18f5e4 第 122 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L122)

<a id="gate-08cb18bf3e9ed641"></a> `LayoutAccum{}.shape()` 必须等于 `LayoutScale{}.shape()`。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L96)

<a id="gate-e2bc3eb0e4748cd3"></a> `LayoutAccum{}.shape()` 必须等于 `LayoutScale{}.shape()`。 [cutlass@df18f5e4 第 97 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L97)

<a id="gate-5164b845a23e40f6"></a> `TensorScale` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 98 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L98)

<a id="gate-ef857b10cc1495f3"></a> `TensorScale` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 94 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L94)

<a id="gate-f1249aead637df51"></a> `TensorScale` 必须满足寄存器存储条件。 [cutlass@71275920 第 98 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L98)

<a id="gate-a5e017b704bdb91c"></a> `TensorScale` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 95 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L95)

<a id="gate-438e71659d544a98"></a> `TensorScaleA` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 121 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L121)

<a id="gate-35ac40b3eb03e7b9"></a> `TensorScaleA` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 116 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L116)

<a id="gate-1a5d9ba2bd53e5b3"></a> `TensorScaleA` 必须满足寄存器存储条件。 [cutlass@71275920 第 121 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L121)

<a id="gate-51c2c1518746d282"></a> `TensorScaleA` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 118 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L118)

<a id="gate-53a032be1ed186bc"></a> `TensorScaleB` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L122)

<a id="gate-6888f3522de0bd4c"></a> `TensorScaleB` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L117)

<a id="gate-8cb1e11f6c39726b"></a> `TensorScaleB` 必须满足寄存器存储条件。 [cutlass@71275920 第 122 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L122)

<a id="gate-cbbaa42b3f3d4790"></a> `TensorScaleB` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 119 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L119)

<a id="gate-2f1fdd04246eb5bb"></a> `LayoutScale` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 97 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L97)

<a id="gate-a609164e69462a28"></a> `LayoutScale` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L93)

<a id="gate-8dda3b06ace6d5ab"></a> `LayoutScale` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 97 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L97)

<a id="gate-b6cc4f74facb2637"></a> `LayoutScale` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 94 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L94)

<a id="gate-b39989ba9b6381ee"></a> `LayoutScaleA` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L119)

<a id="gate-de380d5f8d07598c"></a> `LayoutScaleA` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L114)

<a id="gate-a493e8d98a2bfbf4"></a> `LayoutScaleA` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 119 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L119)

<a id="gate-fe0582ce0c808f37"></a> `LayoutScaleA` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 116 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L116)

<a id="gate-f348a0771c673bb4"></a> `LayoutScaleB` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 120 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L120)

<a id="gate-c4b7151daa6209ec"></a> `LayoutScaleB` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L115)

<a id="gate-9995f6fb5b2c33a3"></a> `LayoutScaleB` 必须满足编译期静态形状或布局条件。 [cutlass@71275920 第 120 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L120)

<a id="gate-823f3ac534f21508"></a> `LayoutScaleB` 必须满足编译期静态形状或布局条件。 [cutlass@df18f5e4 第 117 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/fp8_accumulation.hpp#L117)

<a id="gate-a2a13f893af94486"></a> `size(accum_)` 必须等于 `size(accum_temp_)`。 [cutlass@e8ecfad7 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L82)

<a id="gate-04f2458835abe4d5"></a> `size(accum_)` 必须等于 `size(accum_temp_)`。 [cutlass@e8ecfad7 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L100)

<a id="gate-ebc8ac6e87e9323d"></a> `size(accum_)` 必须等于 `size(accum_temp_)`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L125)

<a id="gate-abedf6d0e22c2513"></a> `size(accum_)` 必须等于 `size(accum_temp_)`。 [cutlass@71275920 第 82 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L82)

<a id="gate-05e06a87a4862e00"></a> `size(accum_)` 必须等于 `size(accum_temp_)`。 [cutlass@71275920 第 100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L100)

<a id="gate-17f8a51dcdf17968"></a> `size(accum_)` 必须等于 `size(accum_temp_)`。 [cutlass@71275920 第 125 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L125)

<a id="gate-f575c1c78d18e151"></a> `size(accum_)` 必须等于 `size(scaleA)`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L126)

<a id="gate-d8b3f58f710bd1a1"></a> `size(accum_)` 必须等于 `size(scaleA)`。 [cutlass@71275920 第 126 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L126)

<a id="gate-2d9c511f3e98fcdf"></a> `size(accum_)` 必须等于 `size(scaleB)`。 [cutlass@e8ecfad7 第 127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L127)

<a id="gate-ede882e40d5e0735"></a> `size(accum_)` 必须等于 `size(scaleB)`。 [cutlass@71275920 第 127 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L127)

## mixed_input_utils · `::convert`

<a id="gate-b8b60f868adca9d2"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 96 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L96)

<a id="gate-d5f138690a0065e4"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L96)

<a id="gate-c851d2ac01e9cd8b"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@147f5673 第 96 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L96)

<a id="gate-eda15ff18fba4e44"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@71275920 第 96 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L96)

<a id="gate-96a673a86e69bdef"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 96 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L96)

<a id="gate-2e8601d255726fec"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L192)

<a id="gate-27d17802e8a7f1d0"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L192)

<a id="gate-ce36fafb2fb4c089"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@147f5673 第 192 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L192)

<a id="gate-d3fc9037887c25ee"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@71275920 第 192 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L192)

<a id="gate-7f8bbecf59c592b4"></a> 同时满足：（`cutlass::int4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 192 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L192)

<a id="gate-446aa17e19a0d052"></a> 同时满足：（`cutlass::int8_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 365 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L365)

<a id="gate-d7e7542125b4a08b"></a> 同时满足：（`cutlass::int8_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 365 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L365)

<a id="gate-acd1285c9b9010be"></a> 同时满足：（`cutlass::int8_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 420 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L420)

<a id="gate-734ce0dab0d717bc"></a> 同时满足：（`cutlass::int8_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 420 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L420)

<a id="gate-502a777c4081f914"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 144 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L144)

<a id="gate-70a7625eddeefde9"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 144 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L144)

<a id="gate-0b07dd6f4cf5be30"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@147f5673 第 144 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L144)

<a id="gate-6330d04f91590e69"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@71275920 第 144 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L144)

<a id="gate-8833079858404c91"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 144 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L144)

<a id="gate-db1a3cdeb438f6bd"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 258 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L258)

<a id="gate-683501b3a85e3f3b"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 258 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L258)

<a id="gate-b4c1439266606a68"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@147f5673 第 258 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L258)

<a id="gate-a9a5263141f86148"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@71275920 第 258 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L258)

<a id="gate-0afc90e1c6f60e7d"></a> 同时满足：（`cutlass::uint4b_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 258 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L258)

<a id="gate-6058bf959351ff76"></a> 同时满足：（`int8_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 365 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L365)

<a id="gate-ab413ca51f9a0ee1"></a> 同时满足：（`int8_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@147f5673 第 365 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L365)

<a id="gate-55f8528845b50b4f"></a> 同时满足：（`int8_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::bfloat16_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@71275920 第 365 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L365)

## mixed_input_utils · `LayoutAwareConvertImpl`

<a id="gate-20d5d9284906ebc0"></a> 同时满足：（`cutlass::float_e5m2_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 323 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L323)

<a id="gate-d3d8e5fd926413b2"></a> 同时满足：（`cutlass::float_e5m2_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@f3fde583 第 323 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L323)

<a id="gate-029956fa7f891098"></a> 同时满足：（`cutlass::float_e5m2_t`、`typename EngineIn::value_type` 必须满足“类型相同”）；（`cutlass::half_t`、`typename EngineOut::value_type` 必须满足“类型相同”）。 [cutlass@147f5673 第 323 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L323)

[返回PORTABLE collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
