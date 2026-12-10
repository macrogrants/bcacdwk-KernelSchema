# PORTABLE gemm · 构建器与关联类型（25）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-906e54355cde16"></a> **`TensorRefPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorRef<Element, Layout> ref_imag`**。

<a id="type-906e54355cde16-6904f9"></a> 元素或操作数表示 `ComplexElement` 在此特化采用 `complex<Element>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref_planar_complex.h#L108)

<a id="type-906e54355cde16-a16739"></a> 所引用的元素和地址布局 `ConstTensorRef` 在此特化采用 `TensorRefPlanarComplex< typename platform::remove_const<Element>::type const, Layout>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref_planar_complex.h#L135)

<a id="type-906e54355cde16-8e478f"></a> 所引用的元素和地址布局 `NonConstTensorRef` 在此特化采用 `TensorRefPlanarComplex< typename platform::remove_const<Element>::type, Layout>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref_planar_complex.h#L140)

<a id="type-654fc981890872"></a> **`TensorUpdateDiagonalFunc`**。

<a id="type-654fc981890872-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1422)

<a id="type-070daf13362638"></a> **`TensorUpdateOffDiagonalFunc`**。

<a id="type-070daf13362638-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_fill.h#L1239)

<a id="type-c6080195190662"></a> **`TensorUpdateOffDiagonalFunc`**。

<a id="type-c6080195190662-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1531)

<a id="type-67d4635d85800a"></a> **`TensorView`**。

<a id="type-67d4635d85800a-7283ef"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `Base`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view.h#L75)

<a id="type-67d4635d85800a-567cbd"></a> 张量引用将元素 `platform::remove_const<Element>::type const` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view.h#L99)

<a id="type-67d4635d85800a-8a4292"></a> 张量引用将元素 `platform::remove_const<Element>::type` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view.h#L104)

<a id="type-629d1fc2c0e939"></a> **`TensorView`**。

<a id="type-629d1fc2c0e939-7283ef"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `Base`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view.h#L75)

<a id="type-629d1fc2c0e939-567cbd"></a> 张量引用将元素 `platform::remove_const<Element>::type const` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view.h#L99)

<a id="type-629d1fc2c0e939-8a4292"></a> 张量引用将元素 `platform::remove_const<Element>::type` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view.h#L104)

<a id="type-e1b705c6c21322"></a> **`TensorViewPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorView<Element, Layout> view_imag`**。

<a id="type-e1b705c6c21322-7283ef"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `Base`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view_planar_complex.h#L76)

<a id="type-e1b705c6c21322-df735b"></a> 张量视图 `ConstTensorView` 在此特化采用 `TensorViewPlanarComplex< typename platform::remove_const<Element>::type const, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view_planar_complex.h#L100)

<a id="type-e1b705c6c21322-68b489"></a> 张量视图 `NonConstTensorView` 在此特化采用 `TensorViewPlanarComplex< typename platform::remove_const<Element>::type, Layout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_view_planar_complex.h#L105)

<a id="type-a8b38cc5f9b396"></a> **`TensorViewPlanarComplex::CUTLASS_HOST_DEVICE cutlass::TensorView<Element, Layout> view_imag`**。

<a id="type-a8b38cc5f9b396-7283ef"></a> 所引用的元素和地址布局 `TensorRef` 在此特化采用 `Base`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view_planar_complex.h#L75)

<a id="type-a8b38cc5f9b396-df735b"></a> 张量视图 `ConstTensorView` 在此特化采用 `TensorViewPlanarComplex< typename platform::remove_const<Element>::type const, Layout>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view_planar_complex.h#L99)

<a id="type-a8b38cc5f9b396-68b489"></a> 张量视图 `NonConstTensorView` 在此特化采用 `TensorViewPlanarComplex< typename platform::remove_const<Element>::type, Layout>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_view_planar_complex.h#L104)

<a id="type-e8997db227e7c5"></a> **`Testbed`**。

<a id="type-e8997db227e7c5-51e65f"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::thread::Mma< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/host/testbed_host.h#L103)

<a id="type-7ff8e3b1c8381d"></a> **`Testbed`**。

<a id="type-7ff8e3b1c8381d-0c149c"></a> 元素或操作数表示 `ElementSoftmax` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/35_gemm_softmax/gemm_softmax.cu#L211)

<a id="type-7ff8e3b1c8381d-0aefdb"></a> 回写路径 `EpilogueFunctorOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementC, 128 / sizeof_bits<ElementC>::value, ElementCompute, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/35_gemm_softmax/gemm_softmax.cu#L232)

<a id="type-fd69e4b49947bb"></a> **`Testbed`**。

<a id="type-fd69e4b49947bb-46f762"></a> 元素或操作数表示 `ElementInputA0` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L269)

<a id="type-fd69e4b49947bb-46109b"></a> 元素或操作数表示 `ElementInputB0` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L270)

<a id="type-fd69e4b49947bb-ee03d6"></a> 坐标到存储偏移的映射 `LayoutInputA0` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L274)

<a id="type-fd69e4b49947bb-dd80a7"></a> 坐标到存储偏移的映射 `LayoutInputB0` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L275)

<a id="type-fd69e4b49947bb-ef1717"></a> 回写路径 `EpilogueFunctorOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementCompute, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L283)

<a id="type-b6ee206a4f63cd"></a> **`Testbed`**。

<a id="type-b6ee206a4f63cd-51e65f"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::thread::Mma< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/thread/testbed.h#L101)

<a id="type-343ccf60fb56f3"></a> **`Testbed`**。

<a id="type-343ccf60fb56f3-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L155)

<a id="type-343ccf60fb56f3-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L156)

<a id="type-3c03215ae0883b"></a> **`Testbed`**。

<a id="type-3c03215ae0883b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed.h#L143)

<a id="type-3c03215ae0883b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed.h#L144)

<a id="type-3ffea52986e5f2"></a> **`Testbed`**。

<a id="type-3ffea52986e5f2-7859b8"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename platform::conditional<(kStages==1), MmaPipelineSingleStage, MmaPipelineTwoStages>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L194)

<a id="type-32ee68f9b22ec6"></a> **`Testbed`**。

<a id="type-32ee68f9b22ec6-51e65f"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::thread::Mma< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/host/testbed_host.h#L103)

<a id="type-374bd0f06e4443"></a> **`Testbed`**。

<a id="type-374bd0f06e4443-0c149c"></a> 元素或操作数表示 `ElementSoftmax` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L211)

<a id="type-374bd0f06e4443-0aefdb"></a> 回写路径 `EpilogueFunctorOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementC, 128 / sizeof_bits<ElementC>::value, ElementCompute, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L232)

<a id="type-cd13be1f5cbe75"></a> **`Testbed`**。

<a id="type-cd13be1f5cbe75-7859b8"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename platform::conditional<(kStages==1), MmaPipelineSingleStage, MmaPipelineTwoStages>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L194)

<a id="type-59f69ce1496ccf"></a> **`Testbed`**。

<a id="type-59f69ce1496ccf-51e65f"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::thread::Mma< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/thread/testbed.h#L101)

<a id="type-950dcbf20f6224"></a> **`Testbed`**。

<a id="type-950dcbf20f6224-51e65f"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::thread::Mma< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/testbed.h#L156)

<a id="type-f7e9aaafaa8278"></a> **`Testbed`**。

<a id="type-f7e9aaafaa8278-46f762"></a> 元素或操作数表示 `ElementInputA0` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L269)

<a id="type-f7e9aaafaa8278-46109b"></a> 元素或操作数表示 `ElementInputB0` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L270)

<a id="type-f7e9aaafaa8278-ee03d6"></a> 坐标到存储偏移的映射 `LayoutInputA0` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L274)

<a id="type-f7e9aaafaa8278-dd80a7"></a> 坐标到存储偏移的映射 `LayoutInputB0` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L275)

<a id="type-f7e9aaafaa8278-ef1717"></a> 回写路径 `EpilogueFunctorOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementCompute, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L283)

<a id="type-9041b7fd0e4eaf"></a> **`Testbed`**。

<a id="type-9041b7fd0e4eaf-0c149c"></a> 元素或操作数表示 `ElementSoftmax` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_softmax.cu#L211)

<a id="type-9041b7fd0e4eaf-0aefdb"></a> 回写路径 `EpilogueFunctorOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementC, 128 / sizeof_bits<ElementC>::value, ElementCompute, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_softmax.cu#L232)

<a id="type-9360671b855ca6"></a> **`Testbed`**。

<a id="type-9360671b855ca6-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed.h#L143)

<a id="type-9360671b855ca6-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed.h#L144)

<a id="type-71dc56aba3ebbb"></a> **`Testbed`**。

<a id="type-71dc56aba3ebbb-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L155)

<a id="type-71dc56aba3ebbb-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L156)

<a id="type-869838cd492c74"></a> **`Testbed3x`**。

<a id="type-869838cd492c74-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3100)

<a id="type-869838cd492c74-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3101)

<a id="type-550fa22472c15a"></a> **`Testbed3x`**。

<a id="type-550fa22472c15a-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2154)

<a id="type-550fa22472c15a-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2155)

<a id="type-8da071efa8b570"></a> **`Testbed3x`**。

<a id="type-8da071efa8b570-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2080)

<a id="type-8da071efa8b570-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2081)

<a id="type-bb73d6b41490b0"></a> **`Testbed3x`**。

<a id="type-bb73d6b41490b0-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3100)

<a id="type-bb73d6b41490b0-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3101)

<a id="type-f5c25fbcde7e0e"></a> **`Testbed3x`**。

<a id="type-f5c25fbcde7e0e-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3098)

<a id="type-f5c25fbcde7e0e-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3099)

<a id="type-76f0cdec2d0520"></a> **`Testbed3x`**。

<a id="type-76f0cdec2d0520-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2156)

<a id="type-76f0cdec2d0520-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2157)

<a id="type-4752d7ed1df3e8"></a> **`Testbed3x`**。

<a id="type-4752d7ed1df3e8-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2156)

<a id="type-4752d7ed1df3e8-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2157)

<a id="type-3b4c3744571a2c"></a> **`Testbed3x`**。

<a id="type-3b4c3744571a2c-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2587)

<a id="type-3b4c3744571a2c-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2588)

<a id="type-087d277cd17c56"></a> **`Testbed3xEVT`**。

<a id="type-087d277cd17c56-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1446)

<a id="type-087d277cd17c56-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1447)

<a id="type-087d277cd17c56-b5cab1"></a> 问题形状类型 `ProblemShapeType` 随 `Kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1452)

<a id="type-ba7f1d359999c7"></a> **`Testbed3xEVT`**。

<a id="type-ba7f1d359999c7-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1454)

<a id="type-ba7f1d359999c7-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1455)

<a id="type-ba7f1d359999c7-b5cab1"></a> 问题形状类型 `ProblemShapeType` 随 `Kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1460)

<a id="type-7bb3529ad6f11b"></a> **`Testbed3xEVT`**。

<a id="type-7bb3529ad6f11b-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1446)

<a id="type-7bb3529ad6f11b-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1447)

<a id="type-7bb3529ad6f11b-b5cab1"></a> 问题形状类型 `ProblemShapeType` 随 `Kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1452)

<a id="type-470aa0e99f78ba"></a> **`Testbed3xEVTnoSmem`**。

<a id="type-470aa0e99f78ba-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1210)

<a id="type-470aa0e99f78ba-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1211)

<a id="type-470aa0e99f78ba-b5cab1"></a> 问题形状类型 `ProblemShapeType` 随 `Kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1216)

<a id="type-369df9b1697e41"></a> **`Testbed3xEVTnoSmem`**。

<a id="type-369df9b1697e41-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1218)

<a id="type-369df9b1697e41-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1219)

<a id="type-369df9b1697e41-b5cab1"></a> 问题形状类型 `ProblemShapeType` 随 `Kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1224)

<a id="type-2a0742ae95079a"></a> **`Testbed3xEVTnoSmem`**。

<a id="type-2a0742ae95079a-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1210)

<a id="type-2a0742ae95079a-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1211)

<a id="type-2a0742ae95079a-b5cab1"></a> 问题形状类型 `ProblemShapeType` 随 `Kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1216)

<a id="type-bbad50d2da301b"></a> **`Testbed3xPlanarComplex`**。

<a id="type-bbad50d2da301b-de6c91"></a> 元素或操作数表示 `ElementC` 在此特化采用 `std::conditional_t<std::is_void_v<typename Gemm::GemmKernel::ElementC>, typename Gemm::GemmKernel::ElementD,typename Gemm::GemmKernel::ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L84)

<a id="type-bbad50d2da301b-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L90)

<a id="type-bbad50d2da301b-a893cf"></a> cluster 的几何 `ClusterShapeType` 随 `Gemm::GemmKernel::CollectiveMainloop::DispatchPolicy` 的关联类型 `ClusterShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L92)

<a id="type-bbad50d2da301b-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L122)

<a id="type-bbad50d2da301b-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L123)

<a id="type-bbad50d2da301b-7a654d"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L124)

<a id="type-bbad50d2da301b-a857df"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array_planar_complex.hpp#L125)

<a id="type-1b0dc09ec30606"></a> **`Testbed3xPlanarComplex`**。

<a id="type-1b0dc09ec30606-de6c91"></a> 元素或操作数表示 `ElementC` 在此特化采用 `std::conditional_t<std::is_void_v<typename Gemm::GemmKernel::ElementC>, typename Gemm::GemmKernel::ElementD,typename Gemm::GemmKernel::ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L84)

<a id="type-1b0dc09ec30606-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L90)

<a id="type-1b0dc09ec30606-a893cf"></a> cluster 的几何 `ClusterShapeType` 随 `Gemm::GemmKernel::CollectiveMainloop::DispatchPolicy` 的关联类型 `ClusterShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L92)

<a id="type-1b0dc09ec30606-f8ddd6"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L122)

<a id="type-1b0dc09ec30606-c4c8ab"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L123)

<a id="type-1b0dc09ec30606-7a654d"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L124)

<a id="type-1b0dc09ec30606-a857df"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `detail::StrideToLayoutTagA_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_planar_complex.hpp#L125)

<a id="type-d9bee9043c72af"></a> **`Testbed3xTensorBroadcast`**。

<a id="type-d9bee9043c72af-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L56)

<a id="type-d9bee9043c72af-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L57)

<a id="type-d9bee9043c72af-b5cab1"></a> 问题形状类型 `ProblemShapeType` 随 `Kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L71)

<a id="type-d9bee9043c72af-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L85)

<a id="type-2df15b23e009b6"></a> **`Testbed3xTensorBroadcast`**。

<a id="type-2df15b23e009b6-808858"></a> 最终 kernel 类型 `Kernel` 随 `Gemm` 的关联类型 `GemmKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L56)

<a id="type-2df15b23e009b6-ce7ba2"></a> 回写路径 `Epilogue` 随 `Gemm::GemmKernel` 的关联类型 `CollectiveEpilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L57)

<a id="type-2df15b23e009b6-b5cab1"></a> 问题形状类型 `ProblemShapeType` 随 `Kernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L71)

<a id="type-2df15b23e009b6-c5eac0"></a> 坐标到存储偏移的映射 `LayoutTagVector` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L85)

<a id="type-f9e322421daf56"></a> **`TestbedAttention`**。

<a id="type-f9e322421daf56-b02129"></a> 元素或操作数表示 `ElementQ` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L386)

<a id="type-f9e322421daf56-d77163"></a> 元素或操作数表示 `ElementK` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L387)

<a id="type-f9e322421daf56-26e910"></a> 元素或操作数表示 `ElementP` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L388)

<a id="type-f9e322421daf56-fa0150"></a> 元素或操作数表示 `ElementV` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L390)

<a id="type-f9e322421daf56-b6d9fe"></a> 元素或操作数表示 `ElementO` 在此特化采用 `output_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L391)

<a id="type-f9e322421daf56-388700"></a> 元素或操作数表示 `ElementOAccum` 在此特化采用 `output_accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L392)

<a id="type-f9e322421daf56-ae183e"></a> 元素或操作数表示 `ElementNorm` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L396)

<a id="type-f9e322421daf56-62271d"></a> 元素或操作数表示 `ElementSum` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L397)

<a id="type-f9e322421daf56-ee0c44"></a> 元素或操作数表示 `ElementSoftmaxCompute` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L398)

<a id="type-f9e322421daf56-623c67"></a> 坐标到存储偏移的映射 `LayoutQ` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L400)

<a id="type-f9e322421daf56-141789"></a> 坐标到存储偏移的映射 `LayoutK` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L401)

<a id="type-f9e322421daf56-c9e0b6"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L402)

<a id="type-f9e322421daf56-245b6c"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L403)

<a id="type-f9e322421daf56-809972"></a> 坐标到存储偏移的映射 `LayoutO` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L404)

<a id="type-087ab22e3216c3"></a> **`TestbedAttention`**。

<a id="type-087ab22e3216c3-52a506"></a> 元素或操作数表示 `ElementQ` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L326)

<a id="type-087ab22e3216c3-2b2a64"></a> 元素或操作数表示 `ElementK` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L327)

<a id="type-087ab22e3216c3-0b3c8e"></a> 元素或操作数表示 `ElementP` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L328)

<a id="type-087ab22e3216c3-75fe77"></a> 元素或操作数表示 `ElementV` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L330)

<a id="type-087ab22e3216c3-74d9cb"></a> 元素或操作数表示 `ElementO` 随 `Attention` 的关联类型 `output_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L331)

<a id="type-087ab22e3216c3-b1cbf8"></a> 元素或操作数表示 `ElementNorm` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L335)

<a id="type-087ab22e3216c3-a1c299"></a> 元素或操作数表示 `ElementSum` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L336)

<a id="type-087ab22e3216c3-bb605d"></a> 元素或操作数表示 `ElementSoftmaxCompute` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L337)

<a id="type-087ab22e3216c3-623c67"></a> 坐标到存储偏移的映射 `LayoutQ` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L339)

<a id="type-087ab22e3216c3-141789"></a> 坐标到存储偏移的映射 `LayoutK` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L340)

<a id="type-087ab22e3216c3-c9e0b6"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L341)

<a id="type-087ab22e3216c3-245b6c"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L342)

<a id="type-087ab22e3216c3-809972"></a> 坐标到存储偏移的映射 `LayoutO` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L343)

<a id="type-eeb900b935e842"></a> **`TestbedAttention`**。

<a id="type-eeb900b935e842-b02129"></a> 元素或操作数表示 `ElementQ` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L386)

<a id="type-eeb900b935e842-d77163"></a> 元素或操作数表示 `ElementK` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L387)

<a id="type-eeb900b935e842-26e910"></a> 元素或操作数表示 `ElementP` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L388)

<a id="type-eeb900b935e842-fa0150"></a> 元素或操作数表示 `ElementV` 在此特化采用 `scalar_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L390)

<a id="type-eeb900b935e842-b6d9fe"></a> 元素或操作数表示 `ElementO` 在此特化采用 `output_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L391)

<a id="type-eeb900b935e842-388700"></a> 元素或操作数表示 `ElementOAccum` 在此特化采用 `output_accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L392)

<a id="type-eeb900b935e842-ae183e"></a> 元素或操作数表示 `ElementNorm` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L396)

<a id="type-eeb900b935e842-62271d"></a> 元素或操作数表示 `ElementSum` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L397)

<a id="type-eeb900b935e842-ee0c44"></a> 元素或操作数表示 `ElementSoftmaxCompute` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L398)

<a id="type-eeb900b935e842-623c67"></a> 坐标到存储偏移的映射 `LayoutQ` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L400)

<a id="type-eeb900b935e842-141789"></a> 坐标到存储偏移的映射 `LayoutK` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L401)

<a id="type-eeb900b935e842-c9e0b6"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L402)

<a id="type-eeb900b935e842-245b6c"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L403)

<a id="type-eeb900b935e842-809972"></a> 坐标到存储偏移的映射 `LayoutO` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L404)

<a id="type-8de5467c7283bb"></a> **`TestbedAttention`**。

<a id="type-8de5467c7283bb-52a506"></a> 元素或操作数表示 `ElementQ` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L326)

<a id="type-8de5467c7283bb-2b2a64"></a> 元素或操作数表示 `ElementK` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L327)

<a id="type-8de5467c7283bb-0b3c8e"></a> 元素或操作数表示 `ElementP` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L328)

<a id="type-8de5467c7283bb-75fe77"></a> 元素或操作数表示 `ElementV` 随 `Attention` 的关联类型 `scalar_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L330)

<a id="type-8de5467c7283bb-74d9cb"></a> 元素或操作数表示 `ElementO` 随 `Attention` 的关联类型 `output_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L331)

<a id="type-8de5467c7283bb-b1cbf8"></a> 元素或操作数表示 `ElementNorm` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L335)

<a id="type-8de5467c7283bb-a1c299"></a> 元素或操作数表示 `ElementSum` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L336)

<a id="type-8de5467c7283bb-bb605d"></a> 元素或操作数表示 `ElementSoftmaxCompute` 随 `Attention` 的关联类型 `accum_t` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L337)

<a id="type-8de5467c7283bb-623c67"></a> 坐标到存储偏移的映射 `LayoutQ` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L339)

<a id="type-8de5467c7283bb-141789"></a> 坐标到存储偏移的映射 `LayoutK` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L340)

<a id="type-8de5467c7283bb-c9e0b6"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L341)

<a id="type-8de5467c7283bb-245b6c"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L342)

<a id="type-8de5467c7283bb-809972"></a> 坐标到存储偏移的映射 `LayoutO` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L343)

<a id="type-d9eca2fd13d823"></a> **`TestbedConv2d`**。

<a id="type-d9eca2fd13d823-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed.h#L81)

<a id="type-d9eca2fd13d823-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed.h#L87)

<a id="type-d9eca2fd13d823-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed.h#L94)

<a id="type-68410881c500ed"></a> **`TestbedConv2dWithReduction`**。

<a id="type-68410881c500ed-53343b"></a> 元素或操作数表示 `ElementT` 随 `EpilogueOutputOp` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_with_reduction_testbed.h#L78)

<a id="type-278b587901ea3b"></a> **`TestbedConv3d`**。

<a id="type-278b587901ea3b-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_testbed.h#L81)

<a id="type-278b587901ea3b-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_testbed.h#L87)

<a id="type-278b587901ea3b-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv3d_testbed.h#L94)

<a id="type-bfceab1394a91d"></a> **`TestbedGemmWithReduction`**。

<a id="type-bfceab1394a91d-26f9c5"></a> 元素或操作数表示 `ElementT` 随 `Gemm::GemmKernel::Epilogue` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed_gemm_with_reduction.h#L101)

<a id="type-744544fc91117b"></a> **`TestbedGemmWithReduction`**。

<a id="type-744544fc91117b-26f9c5"></a> 元素或操作数表示 `ElementT` 随 `Gemm::GemmKernel::Epilogue` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_gemm_with_reduction.h#L101)

<a id="type-001688caa8f656"></a> **`TestbedGemmWithReduction`**。

<a id="type-001688caa8f656-26f9c5"></a> 元素或操作数表示 `ElementT` 随 `Gemm::GemmKernel::Epilogue` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_gemm_with_reduction.h#L101)

<a id="type-d1f0f6709c9a3a"></a> **`TestbedGemv`**。

<a id="type-d1f0f6709c9a3a-245b6c"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L75)

<a id="type-fe2bcc18e57aad"></a> **`TestbedGemv`**。

<a id="type-fe2bcc18e57aad-245b6c"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L75)

<a id="type-c2d312532cf39d"></a> **`TestbedGemvFp4SFDBase`**。

<a id="type-c2d312532cf39d-ec9ab3"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<kVectorSize, kIsKMajorSFD ? UMMA::Major::K : UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L181)

<a id="type-c2d312532cf39d-00c77d"></a> 缩放表示 `Sm100BlockScaledInputConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<kVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L189)

<a id="type-75850a8c88e61c"></a> **`TestbedGemvFp4SFDBase::initialize`**。

<a id="type-75850a8c88e61c-3088fb"></a> `ProblemShapeType` 的形状在该实例绑定为 `Shape<int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L235)

<a id="type-5afa90982f5c26"></a> **`TestbedGemvFp4SFDBase::run_reference`**。

<a id="type-5afa90982f5c26-3088fb"></a> `ProblemShapeType` 的形状在该实例绑定为 `Shape<int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L361)

<a id="type-d2b5f92852bfc5"></a> **`TestbedImpl`**。

<a id="type-d2b5f92852bfc5-89b708"></a> 主循环路径 `HostCollectiveMainloopType` 在此特化采用 `HostCollectiveMainloop<ScheduleType, Gemm, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2674)

<a id="type-d2b5f92852bfc5-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2680)

<a id="type-d2b5f92852bfc5-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2683)

<a id="type-d2b5f92852bfc5-badebf"></a> 元素或操作数表示 `InternalElementA` 随 `Gemm::GemmKernel` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2691)

<a id="type-d2b5f92852bfc5-32ad1c"></a> 元素或操作数表示 `InternalElementB` 随 `Gemm::GemmKernel` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2692)

<a id="type-9face85814a92c"></a> **`TestbedImpl`**。

<a id="type-9face85814a92c-89b708"></a> 主循环路径 `HostCollectiveMainloopType` 在此特化采用 `HostCollectiveMainloop<ScheduleType, Gemm, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1880)

<a id="type-9face85814a92c-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1885)

<a id="type-9face85814a92c-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1888)

<a id="type-fbc1470dfbc51a"></a> **`TestbedImpl`**。

<a id="type-fbc1470dfbc51a-89b708"></a> 主循环路径 `HostCollectiveMainloopType` 在此特化采用 `HostCollectiveMainloop<ScheduleType, Gemm, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1804)

<a id="type-fbc1470dfbc51a-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1809)

<a id="type-fbc1470dfbc51a-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1812)

<a id="type-4962a8006f605f"></a> **`TestbedImpl`**。

<a id="type-4962a8006f605f-89b708"></a> 主循环路径 `HostCollectiveMainloopType` 在此特化采用 `HostCollectiveMainloop<ScheduleType, Gemm, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2674)

<a id="type-4962a8006f605f-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2680)

<a id="type-4962a8006f605f-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2683)

<a id="type-4962a8006f605f-badebf"></a> 元素或操作数表示 `InternalElementA` 随 `Gemm::GemmKernel` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2691)

<a id="type-4962a8006f605f-32ad1c"></a> 元素或操作数表示 `InternalElementB` 随 `Gemm::GemmKernel` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2692)

<a id="type-d9a231ad8e13f0"></a> **`TestbedImpl`**。

<a id="type-d9a231ad8e13f0-89b708"></a> 主循环路径 `HostCollectiveMainloopType` 在此特化采用 `HostCollectiveMainloop<ScheduleType, Gemm, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2674)

<a id="type-d9a231ad8e13f0-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2680)

<a id="type-d9a231ad8e13f0-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2683)

<a id="type-d9a231ad8e13f0-badebf"></a> 元素或操作数表示 `InternalElementA` 随 `Gemm::GemmKernel` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2691)

<a id="type-d9a231ad8e13f0-32ad1c"></a> 元素或操作数表示 `InternalElementB` 随 `Gemm::GemmKernel` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2692)

<a id="type-e7a2b8824ebd65"></a> **`TestbedImpl`**。

<a id="type-e7a2b8824ebd65-89b708"></a> 主循环路径 `HostCollectiveMainloopType` 在此特化采用 `HostCollectiveMainloop<ScheduleType, Gemm, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1880)

<a id="type-e7a2b8824ebd65-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1885)

<a id="type-e7a2b8824ebd65-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1888)

<a id="type-ec8cb9276f108c"></a> **`TestbedImpl`**。

<a id="type-ec8cb9276f108c-89b708"></a> 主循环路径 `HostCollectiveMainloopType` 在此特化采用 `HostCollectiveMainloop<ScheduleType, Gemm, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1880)

<a id="type-ec8cb9276f108c-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1885)

<a id="type-ec8cb9276f108c-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1888)

<a id="type-d306ee219b4f71"></a> **`TestbedImpl`**。

<a id="type-d306ee219b4f71-89b708"></a> 主循环路径 `HostCollectiveMainloopType` 在此特化采用 `HostCollectiveMainloop<ScheduleType, Gemm, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2161)

<a id="type-d306ee219b4f71-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2167)

<a id="type-d306ee219b4f71-54d76d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `typename ElementScalarType<Gemm, ElementCompute>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2170)

<a id="type-d306ee219b4f71-badebf"></a> 元素或操作数表示 `InternalElementA` 随 `Gemm::GemmKernel` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2178)

<a id="type-d306ee219b4f71-32ad1c"></a> 元素或操作数表示 `InternalElementB` 随 `Gemm::GemmKernel` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2179)

<a id="type-e172d992db2863"></a> **`TestbedPlanarComplex`**。

<a id="type-e172d992db2863-e37be2"></a> 线程到元素的映射 `ThreadMapA` 随 `Mma::IteratorA` 的关联类型 `ThreadMap` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L161)

<a id="type-e172d992db2863-ebe88b"></a> 线程到元素的映射 `ThreadMapB` 随 `Mma::IteratorB` 的关联类型 `ThreadMap` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L162)

<a id="type-4603b994cd1e5f"></a> **`TestbedPlanarComplex`**。

<a id="type-4603b994cd1e5f-e37be2"></a> 线程到元素的映射 `ThreadMapA` 随 `Mma::IteratorA` 的关联类型 `ThreadMap` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L161)

<a id="type-4603b994cd1e5f-ebe88b"></a> 线程到元素的映射 `ThreadMapB` 随 `Mma::IteratorB` 的关联类型 `ThreadMap` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_planar_complex_testbed.h#L162)

<a id="type-ae00a42ef0261d"></a> **`TestbedSanity`**。

<a id="type-ae00a42ef0261d-8f7f2e"></a> 矩阵乘加路径 `MmaThreadBlock` 随 `GemmKernel` 的关联类型 `Mma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L115)

<a id="type-ae00a42ef0261d-eb0d8a"></a> 共享内存侧类型 `SmemShapeA` 随 `MmaThreadBlock::Base::SharedStorage` 的关联类型 `ShapeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L121)

<a id="type-ae00a42ef0261d-d12caf"></a> 共享内存侧类型 `SmemShapeB` 随 `MmaThreadBlock::Base::SharedStorage` 的关联类型 `ShapeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L123)

<a id="type-ae00a42ef0261d-f953ac"></a> 矩阵乘加路径 `MmaWarp` 随 `MmaThreadBlock` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L139)

<a id="type-ae00a42ef0261d-18398d"></a> 每线程片段类型 `WarpFragmentA` 随 `MmaWarp` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L145)

<a id="type-ae00a42ef0261d-e52c44"></a> 每线程片段类型 `WarpFragmentB` 随 `MmaWarp` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L146)

<a id="type-ae00a42ef0261d-1af2a1"></a> 每线程片段类型 `WarpFragmentC` 随 `MmaWarp` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L147)

<a id="type-ae00a42ef0261d-a86217"></a> 矩阵乘加路径 `MmaInstruction` 随 `MmaWarp::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L154)

<a id="type-ae00a42ef0261d-e63ec8"></a> 每线程片段类型 `InstructionFragmentA` 随 `MmaInstruction` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L160)

<a id="type-ae00a42ef0261d-7dc4a0"></a> 每线程片段类型 `InstructionFragmentB` 随 `MmaInstruction` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L161)

<a id="type-ae00a42ef0261d-e16852"></a> 每线程片段类型 `InstructionFragmentC` 随 `MmaInstruction` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_sanity.h#L162)

<a id="type-231fcdf95e727c"></a> **`TestbedSanity`**。

<a id="type-231fcdf95e727c-8f7f2e"></a> 矩阵乘加路径 `MmaThreadBlock` 随 `GemmKernel` 的关联类型 `Mma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L115)

<a id="type-231fcdf95e727c-eb0d8a"></a> 共享内存侧类型 `SmemShapeA` 随 `MmaThreadBlock::Base::SharedStorage` 的关联类型 `ShapeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L121)

<a id="type-231fcdf95e727c-d12caf"></a> 共享内存侧类型 `SmemShapeB` 随 `MmaThreadBlock::Base::SharedStorage` 的关联类型 `ShapeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L123)

<a id="type-231fcdf95e727c-f953ac"></a> 矩阵乘加路径 `MmaWarp` 随 `MmaThreadBlock` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L139)

<a id="type-231fcdf95e727c-18398d"></a> 每线程片段类型 `WarpFragmentA` 随 `MmaWarp` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L145)

<a id="type-231fcdf95e727c-e52c44"></a> 每线程片段类型 `WarpFragmentB` 随 `MmaWarp` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L146)

<a id="type-231fcdf95e727c-1af2a1"></a> 每线程片段类型 `WarpFragmentC` 随 `MmaWarp` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L147)

<a id="type-231fcdf95e727c-a86217"></a> 矩阵乘加路径 `MmaInstruction` 随 `MmaWarp::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L154)

<a id="type-231fcdf95e727c-e63ec8"></a> 每线程片段类型 `InstructionFragmentA` 随 `MmaInstruction` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L160)

<a id="type-231fcdf95e727c-7dc4a0"></a> 每线程片段类型 `InstructionFragmentB` 随 `MmaInstruction` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L161)

<a id="type-231fcdf95e727c-e16852"></a> 每线程片段类型 `InstructionFragmentC` 随 `MmaInstruction` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_sanity.h#L162)

<a id="type-30ac14d3029e50"></a> **`TestbedSparseGemmCompressor`**。

<a id="type-30ac14d3029e50-d6df84"></a> 最终 kernel 类型 `CompressorKernel` 随 `Compressor` 的关联类型 `TransformKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L157)

<a id="type-30ac14d3029e50-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L163)

<a id="type-30ac14d3029e50-0075d8"></a> 元素或操作数表示 `ElementE` 随 `CompressorKernel` 的关联类型 `ElementEMmaRaw` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L168)

<a id="type-30ac14d3029e50-1aebaf"></a> 坐标到存储偏移的映射 `LayoutETag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L169)

<a id="type-30ac14d3029e50-ed5ca8"></a> 问题形状类型 `ProblemShapeType` 随 `CompressorKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L172)

<a id="type-30ac14d3029e50-73f12c"></a> 最终 kernel 类型 `CompressorKernelHost` 在此特化采用 `transform::kernel::SM90StructuredSparseCompressorLegacy< ProblemShapeType, ElementA, LayoutATag, SparseConfig>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L180)

<a id="type-2a0cbdb7752a83"></a> **`TestbedSparseGemmCompressor`**。

<a id="type-2a0cbdb7752a83-d6df84"></a> 最终 kernel 类型 `CompressorKernel` 随 `Compressor` 的关联类型 `TransformKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L157)

<a id="type-2a0cbdb7752a83-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L163)

<a id="type-2a0cbdb7752a83-0075d8"></a> 元素或操作数表示 `ElementE` 随 `CompressorKernel` 的关联类型 `ElementEMmaRaw` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L168)

<a id="type-2a0cbdb7752a83-1aebaf"></a> 坐标到存储偏移的映射 `LayoutETag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L169)

<a id="type-2a0cbdb7752a83-ed5ca8"></a> 问题形状类型 `ProblemShapeType` 随 `CompressorKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L172)

<a id="type-2a0cbdb7752a83-73f12c"></a> 最终 kernel 类型 `CompressorKernelHost` 在此特化采用 `transform::kernel::SM90StructuredSparseCompressorLegacy< ProblemShapeType, ElementA, LayoutATag, SparseConfig>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L180)

<a id="type-244843621cdbac"></a> **`TestbedSparseGemmCompressor`**。

<a id="type-244843621cdbac-d6df84"></a> 最终 kernel 类型 `CompressorKernel` 随 `Compressor` 的关联类型 `TransformKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L157)

<a id="type-244843621cdbac-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L163)

<a id="type-244843621cdbac-0075d8"></a> 元素或操作数表示 `ElementE` 随 `CompressorKernel` 的关联类型 `ElementEMmaRaw` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L168)

<a id="type-244843621cdbac-1aebaf"></a> 坐标到存储偏移的映射 `LayoutETag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L169)

<a id="type-244843621cdbac-ed5ca8"></a> 问题形状类型 `ProblemShapeType` 随 `CompressorKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L172)

<a id="type-244843621cdbac-73f12c"></a> 最终 kernel 类型 `CompressorKernelHost` 在此特化采用 `transform::kernel::SM90StructuredSparseCompressorLegacy< ProblemShapeType, ElementA, LayoutATag, SparseConfig>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L180)

<a id="type-9c130dab850d3d"></a> **`TestbedSparseGemmCompressor`**。

<a id="type-9c130dab850d3d-d6df84"></a> 最终 kernel 类型 `CompressorKernel` 随 `Compressor` 的关联类型 `TransformKernel` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L153)

<a id="type-9c130dab850d3d-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L158)

<a id="type-9c130dab850d3d-0075d8"></a> 元素或操作数表示 `ElementE` 随 `CompressorKernel` 的关联类型 `ElementEMmaRaw` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L162)

<a id="type-9c130dab850d3d-1aebaf"></a> 坐标到存储偏移的映射 `LayoutETag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L163)

<a id="type-9c130dab850d3d-ed5ca8"></a> 问题形状类型 `ProblemShapeType` 随 `CompressorKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L166)

<a id="type-9c130dab850d3d-73f12c"></a> 最终 kernel 类型 `CompressorKernelHost` 在此特化采用 `transform::kernel::SM90StructuredSparseCompressorLegacy< ProblemShapeType, ElementA, LayoutATag, SparseConfig>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/testbed_sparse_gemm_compressor.hpp#L174)

<a id="type-25b17bb3a830e2"></a> **`Testbed_reduce_device`**。

<a id="type-25b17bb3a830e2-4a8e46"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/testbed.h#L159)

<a id="type-97c17607f8d8db"></a> **`TileSmemLoader`**。

<a id="type-97c17607f8d8db-6e450a"></a> tile 的表示 `SmemTile` 在此特化采用 `AlignedBuffer<scalar_t, ThreadblockTileShape::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L51)

<a id="type-97c17607f8d8db-e83124"></a> 访问器类型与遍历方向 `GmemTileIterator` 在此特化采用 `transform::threadblock::PredicatedTileIterator< ThreadblockTileShape, scalar_t, layout::RowMajor, 0, ThreadMap>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L61)

<a id="type-97c17607f8d8db-142152"></a> 访问器类型与遍历方向 `SmemTileIterator` 在此特化采用 `transform::threadblock::RegularTileIterator< ThreadblockTileShape, scalar_t, layout::RowMajor, 0, ThreadMap>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L69)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
