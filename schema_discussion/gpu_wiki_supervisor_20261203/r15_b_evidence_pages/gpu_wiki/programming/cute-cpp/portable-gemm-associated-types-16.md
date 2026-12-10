# PORTABLE gemm · 构建器与关联类型（16）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-d37ceefa4f0351"></a> **`MmaMainloopFusionBase`**。

<a id="type-d37ceefa4f0351-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L108)

<a id="type-d37ceefa4f0351-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L120)

<a id="type-d37ceefa4f0351-af0ec8"></a> 张量引用将元素 `ElementScaleBias` 与实际布局 `LayoutScaleBias` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L123)

<a id="type-d37ceefa4f0351-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L126)

<a id="type-bbfcea1781518f"></a> **`MmaMainloopFusionBase`**。

<a id="type-bbfcea1781518f-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L91)

<a id="type-bbfcea1781518f-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L103)

<a id="type-bbfcea1781518f-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L106)

<a id="type-67de22cafe744d"></a> **`MmaMainloopFusionBase`**。

<a id="type-67de22cafe744d-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L108)

<a id="type-67de22cafe744d-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L120)

<a id="type-67de22cafe744d-af0ec8"></a> 张量引用将元素 `ElementScaleBias` 与实际布局 `LayoutScaleBias` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L123)

<a id="type-67de22cafe744d-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L126)

<a id="type-49dc188d6fcb90"></a> **`MmaMainloopFusionBase`**。

<a id="type-49dc188d6fcb90-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L91)

<a id="type-49dc188d6fcb90-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L103)

<a id="type-49dc188d6fcb90-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L106)

<a id="type-3b91b6f7c76906"></a> **`MmaMainloopFusionBase`**。

<a id="type-3b91b6f7c76906-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L91)

<a id="type-3b91b6f7c76906-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L103)

<a id="type-3b91b6f7c76906-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L106)

<a id="type-d60dbfc66bdcae"></a> **`MmaMainloopFusionBase::MmaLayernormMainloopFusionMultistage::copy_tiles_and_advance`**。

<a id="type-d60dbfc66bdcae-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L384)

<a id="type-d60dbfc66bdcae-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L385)

<a id="type-d60dbfc66bdcae-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L386)

<a id="type-d60dbfc66bdcae-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L387)

<a id="type-d60dbfc66bdcae-e9424b"></a> 每线程片段类型 `WarpLoadedFragmentVarMean` 随 `IteratorVarMean` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L389)

<a id="type-d60dbfc66bdcae-1bb863"></a> 每线程片段类型 `WarpLoadedFragmentGammaBeta` 随 `WarpIteratorGammaBeta` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L390)

<a id="type-0851f8847c36bc"></a> **`MmaMainloopFusionBase::MmaLayernormMainloopFusionMultistage::copy_tiles_and_advance`**。

<a id="type-0851f8847c36bc-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L384)

<a id="type-0851f8847c36bc-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L385)

<a id="type-0851f8847c36bc-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L386)

<a id="type-0851f8847c36bc-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L387)

<a id="type-0851f8847c36bc-e9424b"></a> 每线程片段类型 `WarpLoadedFragmentVarMean` 随 `IteratorVarMean` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L389)

<a id="type-0851f8847c36bc-1bb863"></a> 每线程片段类型 `WarpLoadedFragmentGammaBeta` 随 `WarpIteratorGammaBeta` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L390)

<a id="type-9ba15c3d0b003b"></a> **`MmaMainloopFusionBase::MmaLayernormMainloopFusionMultistage::copy_tiles_and_advance`**。

<a id="type-9ba15c3d0b003b-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L384)

<a id="type-9ba15c3d0b003b-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L385)

<a id="type-9ba15c3d0b003b-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L386)

<a id="type-9ba15c3d0b003b-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L387)

<a id="type-9ba15c3d0b003b-e9424b"></a> 每线程片段类型 `WarpLoadedFragmentVarMean` 随 `IteratorVarMean` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L389)

<a id="type-9ba15c3d0b003b-1bb863"></a> 每线程片段类型 `WarpLoadedFragmentGammaBeta` 随 `WarpIteratorGammaBeta` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L390)

<a id="type-46540437cb13c4"></a> **`MmaMainloopFusionBase::MmaSoftmaxMainloopFusionMultistage::copy_tiles_and_advance`**。

<a id="type-46540437cb13c4-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L319)

<a id="type-46540437cb13c4-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L320)

<a id="type-46540437cb13c4-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L321)

<a id="type-46540437cb13c4-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L322)

<a id="type-46540437cb13c4-ca4870"></a> 每线程片段类型 `WarpLoadedFragmentNormSum` 随 `IteratorNormSum` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L324)

<a id="type-e02c6ddf5850b9"></a> **`MmaMainloopFusionBase::MmaSoftmaxMainloopFusionMultistage::copy_tiles_and_advance`**。

<a id="type-e02c6ddf5850b9-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L319)

<a id="type-e02c6ddf5850b9-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L320)

<a id="type-e02c6ddf5850b9-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L321)

<a id="type-e02c6ddf5850b9-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L322)

<a id="type-e02c6ddf5850b9-ca4870"></a> 每线程片段类型 `WarpLoadedFragmentNormSum` 随 `IteratorNormSum` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L324)

<a id="type-8863d02a8af76d"></a> **`MmaMainloopFusionBase::MmaSoftmaxMainloopFusionMultistage::copy_tiles_and_advance`**。

<a id="type-8863d02a8af76d-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L319)

<a id="type-8863d02a8af76d-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L320)

<a id="type-8863d02a8af76d-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L321)

<a id="type-8863d02a8af76d-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L322)

<a id="type-8863d02a8af76d-ca4870"></a> 每线程片段类型 `WarpLoadedFragmentNormSum` 随 `IteratorNormSum` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L324)

<a id="type-c91bdf84015f72"></a> **`MmaMixedInputTensorOp`**。

<a id="type-c91bdf84015f72-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L376)

<a id="type-c91bdf84015f72-87c373"></a> 元素或操作数表示 `ElementAMma` 随 `ArchMmaOperator` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L379)

<a id="type-c91bdf84015f72-7f58ae"></a> 元素或操作数表示 `ElementBMma` 随 `ArchMmaOperator` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L382)

<a id="type-c91bdf84015f72-d3f049"></a> 元素或操作数表示 `MmaElementC` 随 `ArchMmaOperator` 的关联类型 `ElementC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L385)

<a id="type-c91bdf84015f72-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L431)

<a id="type-c91bdf84015f72-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L447)

<a id="type-c91bdf84015f72-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L458)

<a id="type-c91bdf84015f72-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L461)

<a id="type-21ff63b2968675"></a> **`MmaMixedInputTensorOp`**。

<a id="type-21ff63b2968675-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L374)

<a id="type-21ff63b2968675-27dd6e"></a> 元素或操作数表示 `MmaElementA` 随 `ArchMmaOperator` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L377)

<a id="type-21ff63b2968675-d9483f"></a> 元素或操作数表示 `MmaElementB` 随 `ArchMmaOperator` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L380)

<a id="type-21ff63b2968675-d3f049"></a> 元素或操作数表示 `MmaElementC` 随 `ArchMmaOperator` 的关联类型 `ElementC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L383)

<a id="type-21ff63b2968675-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L429)

<a id="type-21ff63b2968675-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L445)

<a id="type-21ff63b2968675-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L456)

<a id="type-21ff63b2968675-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L459)

<a id="type-35b3bd110b1f9d"></a> **`MmaMixedInputTensorOp`**。

<a id="type-35b3bd110b1f9d-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L376)

<a id="type-35b3bd110b1f9d-87c373"></a> 元素或操作数表示 `ElementAMma` 随 `ArchMmaOperator` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L379)

<a id="type-35b3bd110b1f9d-7f58ae"></a> 元素或操作数表示 `ElementBMma` 随 `ArchMmaOperator` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L382)

<a id="type-35b3bd110b1f9d-d3f049"></a> 元素或操作数表示 `MmaElementC` 随 `ArchMmaOperator` 的关联类型 `ElementC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L385)

<a id="type-35b3bd110b1f9d-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L431)

<a id="type-35b3bd110b1f9d-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L447)

<a id="type-35b3bd110b1f9d-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L458)

<a id="type-35b3bd110b1f9d-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L461)

<a id="type-61e1b33b9e95c6"></a> **`MmaMixedInputTensorOp`**。

<a id="type-61e1b33b9e95c6-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L376)

<a id="type-61e1b33b9e95c6-87c373"></a> 元素或操作数表示 `ElementAMma` 随 `ArchMmaOperator` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L379)

<a id="type-61e1b33b9e95c6-7f58ae"></a> 元素或操作数表示 `ElementBMma` 随 `ArchMmaOperator` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L382)

<a id="type-61e1b33b9e95c6-d3f049"></a> 元素或操作数表示 `MmaElementC` 随 `ArchMmaOperator` 的关联类型 `ElementC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L385)

<a id="type-61e1b33b9e95c6-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L431)

<a id="type-61e1b33b9e95c6-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L447)

<a id="type-61e1b33b9e95c6-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L458)

<a id="type-61e1b33b9e95c6-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_mixed_input_tensor_op.h#L461)

<a id="type-0f50ea67a5a3d5"></a> **`MmaMultistage::PipeState::advance_smem_read_stage`**。

<a id="type-0f50ea67a5a3d5-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/mma_multistage.h#L169)

<a id="type-0f50ea67a5a3d5-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/mma_multistage.h#L170)

<a id="type-0f50ea67a5a3d5-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/mma_multistage.h#L171)

<a id="type-0f50ea67a5a3d5-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/mma_multistage.h#L172)

<a id="type-18163c598b595a"></a> **`MmaMultistage::PipeState::advance_smem_read_stage`**。

<a id="type-18163c598b595a-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_multistage.h#L169)

<a id="type-18163c598b595a-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_multistage.h#L170)

<a id="type-18163c598b595a-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_multistage.h#L171)

<a id="type-18163c598b595a-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_multistage.h#L172)

<a id="type-c1a9e4ac838f1a"></a> **`MmaMultistage::PipeState::advance_smem_read_stage`**。

<a id="type-c1a9e4ac838f1a-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage.h#L169)

<a id="type-c1a9e4ac838f1a-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage.h#L170)

<a id="type-c1a9e4ac838f1a-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage.h#L171)

<a id="type-c1a9e4ac838f1a-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage.h#L172)

<a id="type-a04e5d99c8b4e7"></a> **`MmaMultistage::PipeState::advance_smem_read_stage`**。

<a id="type-a04e5d99c8b4e7-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_multistage.h#L169)

<a id="type-a04e5d99c8b4e7-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_multistage.h#L170)

<a id="type-a04e5d99c8b4e7-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_multistage.h#L171)

<a id="type-a04e5d99c8b4e7-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_multistage.h#L172)

<a id="type-b5652a8d5fe35e"></a> **`MmaMultistageBlockwise`**。

<a id="type-b5652a8d5fe35e-2da0e7"></a> 矩阵乘加路径 `BaseMma` 在此特化采用 `MmaMultistage<Shape_, IteratorA_, SmemIteratorA_, CacheOpA, IteratorB_, SmemIteratorB_, CacheOpB, ElementC_, LayoutC_, Policy_, Stages, SharedMemoryClear, Enable>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_multistage_blockwise.h#L151)

<a id="type-6b0d6268bd12c2"></a> **`MmaMultistageFromSharedMemory`**。

<a id="type-6b0d6268bd12c2-103219"></a> 访问器类型与遍历方向 `WarpIteratorAScale` 在此特化采用 `typename platform::conditional< ScaleOperandA, WarpIteratorA1, NoOpWarpIteratorScale<typename WarpIteratorA1::TensorRef>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L755)

<a id="type-6b0d6268bd12c2-071602"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L805)

<a id="type-6b0d6268bd12c2-6ad55d"></a> 每线程片段类型 `WarpLoadedFragmentA1Scale` 随 `WarpIteratorAScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L808)

<a id="type-6b0d6268bd12c2-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L809)

<a id="type-6b0d6268bd12c2-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L810)

<a id="type-6b0d6268bd12c2-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L811)

<a id="type-6b0d6268bd12c2-fd14ad"></a> 每线程片段类型 `FragmentAScaler` 在此特化采用 `FragmentElementwiseScaler< WarpLoadedFragmentA1, WarpLoadedFragmentA1Scale, ScaleOperandA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L815)

<a id="type-a0c20d2bd460b1"></a> **`MmaMultistageFromSharedMemory`**。

<a id="type-a0c20d2bd460b1-103219"></a> 访问器类型与遍历方向 `WarpIteratorAScale` 在此特化采用 `typename platform::conditional< ScaleOperandA, WarpIteratorA1, NoOpWarpIteratorScale<typename WarpIteratorA1::TensorRef>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L755)

<a id="type-a0c20d2bd460b1-071602"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L805)

<a id="type-a0c20d2bd460b1-6ad55d"></a> 每线程片段类型 `WarpLoadedFragmentA1Scale` 随 `WarpIteratorAScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L808)

<a id="type-a0c20d2bd460b1-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L809)

<a id="type-a0c20d2bd460b1-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L810)

<a id="type-a0c20d2bd460b1-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L811)

<a id="type-a0c20d2bd460b1-fd14ad"></a> 每线程片段类型 `FragmentAScaler` 在此特化采用 `FragmentElementwiseScaler< WarpLoadedFragmentA1, WarpLoadedFragmentA1Scale, ScaleOperandA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L815)

<a id="type-c6df41573b93c7"></a> **`MmaMultistageFromSharedMemory`**。

<a id="type-c6df41573b93c7-103219"></a> 访问器类型与遍历方向 `WarpIteratorAScale` 在此特化采用 `typename platform::conditional< ScaleOperandA, WarpIteratorA1, NoOpWarpIteratorScale<typename WarpIteratorA1::TensorRef>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L755)

<a id="type-c6df41573b93c7-071602"></a> 每线程片段类型 `WarpLoadedFragmentA1` 随 `Operator1` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L805)

<a id="type-c6df41573b93c7-6ad55d"></a> 每线程片段类型 `WarpLoadedFragmentA1Scale` 随 `WarpIteratorAScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L808)

<a id="type-c6df41573b93c7-fb79dd"></a> 每线程片段类型 `WarpLoadedFragmentB1` 随 `Operator1` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L809)

<a id="type-c6df41573b93c7-c24746"></a> 每线程片段类型 `WarpTransformedFragmentA1` 随 `Operator1` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L810)

<a id="type-c6df41573b93c7-227a0e"></a> 每线程片段类型 `WarpTransformedFragmentB1` 随 `Operator1` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L811)

<a id="type-c6df41573b93c7-fd14ad"></a> 每线程片段类型 `FragmentAScaler` 在此特化采用 `FragmentElementwiseScaler< WarpLoadedFragmentA1, WarpLoadedFragmentA1Scale, ScaleOperandA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L815)

<a id="type-285c1defca2d1a"></a> **`MmaPipelinedFromSharedMemory`**。

<a id="type-285c1defca2d1a-28e16d"></a> 访问器类型与遍历方向 `WarpIteratorAScale` 在此特化采用 `typename platform::conditional< ScaleOperandA, WarpIteratorA, NoOpWarpIteratorScale<typename WarpIteratorA::TensorRef>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L389)

<a id="type-285c1defca2d1a-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L429)

<a id="type-285c1defca2d1a-d58069"></a> 每线程片段类型 `WarpFragmentAScale` 随 `WarpIteratorAScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L433)

<a id="type-285c1defca2d1a-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L435)

<a id="type-285c1defca2d1a-9a0170"></a> 每线程片段类型 `FragmentAScaler` 在此特化采用 `FragmentElementwiseScaler< WarpFragmentA, WarpFragmentAScale, ScaleOperandA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L439)

<a id="type-c8575736446ea3"></a> **`MmaPipelinedFromSharedMemory`**。

<a id="type-c8575736446ea3-28e16d"></a> 访问器类型与遍历方向 `WarpIteratorAScale` 在此特化采用 `typename platform::conditional< ScaleOperandA, WarpIteratorA, NoOpWarpIteratorScale<typename WarpIteratorA::TensorRef>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L389)

<a id="type-c8575736446ea3-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L429)

<a id="type-c8575736446ea3-d58069"></a> 每线程片段类型 `WarpFragmentAScale` 随 `WarpIteratorAScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L433)

<a id="type-c8575736446ea3-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L435)

<a id="type-c8575736446ea3-9a0170"></a> 每线程片段类型 `FragmentAScaler` 在此特化采用 `FragmentElementwiseScaler< WarpFragmentA, WarpFragmentAScale, ScaleOperandA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L439)

<a id="type-6d0800bd8c0bdb"></a> **`MmaPipelinedFromSharedMemory`**。

<a id="type-6d0800bd8c0bdb-28e16d"></a> 访问器类型与遍历方向 `WarpIteratorAScale` 在此特化采用 `typename platform::conditional< ScaleOperandA, WarpIteratorA, NoOpWarpIteratorScale<typename WarpIteratorA::TensorRef>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L389)

<a id="type-6d0800bd8c0bdb-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L429)

<a id="type-6d0800bd8c0bdb-d58069"></a> 每线程片段类型 `WarpFragmentAScale` 随 `WarpIteratorAScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L433)

<a id="type-6d0800bd8c0bdb-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L435)

<a id="type-6d0800bd8c0bdb-9a0170"></a> 每线程片段类型 `FragmentAScaler` 在此特化采用 `FragmentElementwiseScaler< WarpFragmentA, WarpFragmentAScale, ScaleOperandA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L439)

<a id="type-da76575133f30e"></a> **`MmaPlanarComplex`**。

<a id="type-da76575133f30e-0ed2e6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Operator::Shape::kM / Operator::Policy::Operator::Shape::kM, Operator::Shape::kN / Operator::Policy::Operator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_planar_complex.h#L107)

<a id="type-1cb20e871e1236"></a> **`MmaPlanarComplex`**。

<a id="type-1cb20e871e1236-0ed2e6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Operator::Shape::kM / Operator::Policy::Operator::Shape::kM, Operator::Shape::kN / Operator::Policy::Operator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_planar_complex.h#L107)

<a id="type-bf5498599ab56f"></a> **`MmaPlanarComplex`**。

<a id="type-bf5498599ab56f-0ed2e6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< Operator::Shape::kM / Operator::Policy::Operator::Shape::kM, Operator::Shape::kN / Operator::Policy::Operator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_planar_complex.h#L107)

<a id="type-673fdafb6a13a8"></a> **`MmaPlanarComplexBase`**。

<a id="type-673fdafb6a13a8-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L84)

<a id="type-673fdafb6a13a8-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L96)

<a id="type-673fdafb6a13a8-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L99)

<a id="type-ead8981c33eec8"></a> **`MmaPlanarComplexBase`**。

<a id="type-ead8981c33eec8-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L84)

<a id="type-ead8981c33eec8-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L96)

<a id="type-ead8981c33eec8-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L99)

<a id="type-b3214d3508ecfb"></a> **`MmaPlanarComplexBase`**。

<a id="type-b3214d3508ecfb-148945"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L84)

<a id="type-b3214d3508ecfb-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L96)

<a id="type-b3214d3508ecfb-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L99)

<a id="type-1518a9f47aee12"></a> **`MmaPlanarComplexMultistage::copy_tiles_and_advance`**。

<a id="type-1518a9f47aee12-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L173)

<a id="type-1518a9f47aee12-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L174)

<a id="type-8601583938ac63"></a> **`MmaPlanarComplexMultistage::copy_tiles_and_advance`**。

<a id="type-8601583938ac63-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L173)

<a id="type-8601583938ac63-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L174)

<a id="type-9375737ca7c286"></a> **`MmaPlanarComplexMultistage::copy_tiles_and_advance`**。

<a id="type-9375737ca7c286-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L173)

<a id="type-9375737ca7c286-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L174)

<a id="type-1fed2752b8d843"></a> **`MmaPlanarComplexMultistage::copy_tiles_and_advance`**。

<a id="type-1fed2752b8d843-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L173)

<a id="type-1fed2752b8d843-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_multistage.h#L174)

<a id="type-c9fd4ddf7a96c5"></a> **`MmaPlanarComplexPipelined::warp_mma_planar_complex`**。

<a id="type-c9fd4ddf7a96c5-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_pipelined.h#L139)

<a id="type-c9fd4ddf7a96c5-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_pipelined.h#L140)

<a id="type-77ac65a20a9d69"></a> **`MmaPlanarComplexPipelined::warp_mma_planar_complex`**。

<a id="type-77ac65a20a9d69-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_pipelined.h#L139)

<a id="type-77ac65a20a9d69-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_pipelined.h#L140)

<a id="type-b3e16c878baf76"></a> **`MmaPlanarComplexPipelined::warp_mma_planar_complex`**。

<a id="type-b3e16c878baf76-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_pipelined.h#L139)

<a id="type-b3e16c878baf76-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_pipelined.h#L140)

<a id="type-83a2404aeb5fec"></a> **`MmaSimtPolicy`**。

<a id="type-83a2404aeb5fec-18ee6c"></a> MMA 几何 `MmaShape` 在此特化采用 `LaneMmaShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_policy.h#L56)

<a id="type-24ccfd0e0aea0d"></a> **`MmaSimtPolicy`**。

<a id="type-24ccfd0e0aea0d-18ee6c"></a> MMA 几何 `MmaShape` 在此特化采用 `LaneMmaShape`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_policy.h#L56)

<a id="type-2999f6706fc5e9"></a> **`MmaSimtPolicy`**。

<a id="type-2999f6706fc5e9-18ee6c"></a> MMA 几何 `MmaShape` 在此特化采用 `LaneMmaShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_policy.h#L56)

<a id="type-6f16e8eaa202f9"></a> **`MmaSimtTileIterator`**。

<a id="type-6f16e8eaa202f9-b5b490"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1462)

<a id="type-6f16e8eaa202f9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1468)

<a id="type-6f16e8eaa202f9-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1501)

<a id="type-6f16e8eaa202f9-758869"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1510)

<a id="type-09848e11664d28"></a> **`MmaSimtTileIterator`**。

<a id="type-09848e11664d28-b5b490"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1462)

<a id="type-09848e11664d28-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1468)

<a id="type-09848e11664d28-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1501)

<a id="type-09848e11664d28-758869"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1510)

<a id="type-fba257ce1dbb05"></a> **`MmaSimtTileIterator`**。

<a id="type-fba257ce1dbb05-b5b490"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1462)

<a id="type-fba257ce1dbb05-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1468)

<a id="type-fba257ce1dbb05-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1501)

<a id="type-fba257ce1dbb05-758869"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1510)

<a id="type-fbe167e8410adc"></a> **`MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-fbe167e8410adc-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L111)

<a id="type-fbe167e8410adc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L117)

<a id="type-fbe167e8410adc-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L141)

<a id="type-fbe167e8410adc-9cf0ce"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L150)

<a id="type-b420dc9ea9ec8d"></a> **`MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-b420dc9ea9ec8d-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L111)

<a id="type-b420dc9ea9ec8d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L117)

<a id="type-b420dc9ea9ec8d-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L141)

<a id="type-b420dc9ea9ec8d-9cf0ce"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L150)

<a id="type-0fbab2212fb537"></a> **`MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-0fbab2212fb537-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L111)

<a id="type-0fbab2212fb537-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L117)

<a id="type-0fbab2212fb537-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L141)

<a id="type-0fbab2212fb537-9cf0ce"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L150)

<a id="type-ed468b125e2564"></a> **`MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-ed468b125e2564-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L321)

<a id="type-ed468b125e2564-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L327)

<a id="type-ed468b125e2564-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L351)

<a id="type-ed468b125e2564-9cf0ce"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L360)

<a id="type-c02933258c0683"></a> **`MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-c02933258c0683-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L321)

<a id="type-c02933258c0683-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L327)

<a id="type-c02933258c0683-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L351)

<a id="type-c02933258c0683-9cf0ce"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L360)

<a id="type-bdcc67fa4d21be"></a> **`MmaSimtTileIterator<Shape_, Operand::kA, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-bdcc67fa4d21be-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L321)

<a id="type-bdcc67fa4d21be-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L327)

<a id="type-bdcc67fa4d21be-e2d002"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L351)

<a id="type-bdcc67fa4d21be-9cf0ce"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L360)

<a id="type-55b6e995386804"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-55b6e995386804-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L784)

<a id="type-55b6e995386804-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L790)

<a id="type-55b6e995386804-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L814)

<a id="type-55b6e995386804-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L823)

<a id="type-d9f319d22d6b93"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-d9f319d22d6b93-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L784)

<a id="type-d9f319d22d6b93-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L790)

<a id="type-d9f319d22d6b93-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L814)

<a id="type-d9f319d22d6b93-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L823)

<a id="type-c1a606aae1351c"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::ColumnMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-c1a606aae1351c-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L784)

<a id="type-c1a606aae1351c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L790)

<a id="type-c1a606aae1351c-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L814)

<a id="type-c1a606aae1351c-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L823)

<a id="type-bb38e14bcc103b"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-bb38e14bcc103b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L574)

<a id="type-bb38e14bcc103b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L580)

<a id="type-bb38e14bcc103b-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L604)

<a id="type-bb38e14bcc103b-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L613)

<a id="type-052d45a8a203ad"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-052d45a8a203ad-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L574)

<a id="type-052d45a8a203ad-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L580)

<a id="type-052d45a8a203ad-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L604)

<a id="type-052d45a8a203ad-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L613)

<a id="type-a296b2f51d708c"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajor, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-a296b2f51d708c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L574)

<a id="type-a296b2f51d708c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L580)

<a id="type-a296b2f51d708c-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L604)

<a id="type-a296b2f51d708c-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L613)

<a id="type-99305839e331d7"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajorInterleaved<4>, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-99305839e331d7-e89c43"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1688)

<a id="type-99305839e331d7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1694)

<a id="type-99305839e331d7-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1727)

<a id="type-99305839e331d7-0a1522"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kK, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1736)

<a id="type-70f420a8a5c140"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajorInterleaved<4>, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-70f420a8a5c140-e89c43"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1688)

<a id="type-70f420a8a5c140-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1694)

<a id="type-70f420a8a5c140-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1727)

<a id="type-70f420a8a5c140-0a1522"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kK, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1736)

<a id="type-0116f9d2767071"></a> **`MmaSimtTileIterator<Shape_, Operand::kB, Element_, layout::RowMajorInterleaved<4>, Policy_, PartitionsK, PartitionGroupSize>`**。

<a id="type-0116f9d2767071-e89c43"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1688)

<a id="type-0116f9d2767071-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1694)

<a id="type-0116f9d2767071-e1520f"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1727)

<a id="type-0116f9d2767071-0a1522"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kK, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1736)

<a id="type-d4879b233e1169"></a> **`MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::ColumnMajor, Policy_>`**。

<a id="type-d4879b233e1169-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1031)

<a id="type-d4879b233e1169-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1037)

<a id="type-d4879b233e1169-723edb"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1064)

<a id="type-d4879b233e1169-7b6002"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1074)

<a id="type-c0b56be73e9295"></a> **`MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::ColumnMajor, Policy_>`**。

<a id="type-c0b56be73e9295-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1031)

<a id="type-c0b56be73e9295-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1037)

<a id="type-c0b56be73e9295-723edb"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1064)

<a id="type-c0b56be73e9295-7b6002"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1074)

<a id="type-5ec925eec95085"></a> **`MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::ColumnMajor, Policy_>`**。

<a id="type-5ec925eec95085-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1031)

<a id="type-5ec925eec95085-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1037)

<a id="type-5ec925eec95085-723edb"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1064)

<a id="type-5ec925eec95085-7b6002"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1074)

<a id="type-66302cbf7e701d"></a> **`MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::RowMajor, Policy_>`**。

<a id="type-66302cbf7e701d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1243)

<a id="type-66302cbf7e701d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1249)

<a id="type-66302cbf7e701d-723edb"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1276)

<a id="type-66302cbf7e701d-7b6002"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1286)

<a id="type-5b7b257b21ec15"></a> **`MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::RowMajor, Policy_>`**。

<a id="type-5b7b257b21ec15-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1243)

<a id="type-5b7b257b21ec15-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1249)

<a id="type-5b7b257b21ec15-723edb"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1276)

<a id="type-5b7b257b21ec15-7b6002"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1286)

<a id="type-16824e8515938d"></a> **`MmaSimtTileIterator<Shape_, Operand::kC, Element_, layout::RowMajor, Policy_>`**。

<a id="type-16824e8515938d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1243)

<a id="type-16824e8515938d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1249)

<a id="type-16824e8515938d-723edb"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< Shape::kRow / Policy::WarpShape::kRow, Shape::kColumn / Policy::WarpShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1276)

<a id="type-16824e8515938d-7b6002"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow / Policy::LaneMmaShape::kM, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_simt_tile_iterator.h#L1286)

<a id="type-e7211518f2aee4"></a> **`MmaSingleStage::operator()`**。

<a id="type-e7211518f2aee4-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_singlestage.h#L126)

<a id="type-e7211518f2aee4-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_singlestage.h#L127)

<a id="type-84c144189b03ad"></a> **`MmaSingleStage::operator()`**。

<a id="type-84c144189b03ad-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_singlestage.h#L126)

<a id="type-84c144189b03ad-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_singlestage.h#L127)

<a id="type-40bb07cbfb51f5"></a> **`MmaSingleStage::operator()`**。

<a id="type-40bb07cbfb51f5-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_singlestage.h#L126)

<a id="type-40bb07cbfb51f5-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_singlestage.h#L127)

<a id="type-c610baf8cfd26e"></a> **`MmaSingleStage::operator()`**。

<a id="type-c610baf8cfd26e-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_singlestage.h#L126)

<a id="type-c610baf8cfd26e-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/mma_singlestage.h#L127)

<a id="type-73d25ff56be27f"></a> **`MmaTensorOp`**。

<a id="type-73d25ff56be27f-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op.h#L194)

<a id="type-73d25ff56be27f-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op.h#L265)

<a id="type-faaaaba9cecc73"></a> **`MmaTensorOp`**。

<a id="type-faaaaba9cecc73-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op.h#L194)

<a id="type-faaaaba9cecc73-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op.h#L263)

<a id="type-981168661cefa1"></a> **`MmaTensorOp`**。

<a id="type-981168661cefa1-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op.h#L194)

<a id="type-981168661cefa1-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op.h#L265)

<a id="type-aa7559dba7d517"></a> **`MmaTensorOp`**。

<a id="type-aa7559dba7d517-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op.h#L194)

<a id="type-aa7559dba7d517-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op.h#L263)

<a id="type-b0058683e42a9d"></a> **`MmaTensorOp::operator()`**。

<a id="type-b0058683e42a9d-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op.h#L294)

<a id="type-b0058683e42a9d-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op.h#L295)

<a id="type-b0058683e42a9d-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op.h#L296)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
