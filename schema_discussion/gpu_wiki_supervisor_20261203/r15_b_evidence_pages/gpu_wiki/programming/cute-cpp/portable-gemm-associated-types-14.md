# PORTABLE gemm · 构建器与关联类型（14）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e33c84c241bebf"></a> **`ImplicitGemmConvolution`**。

<a id="type-e33c84c241bebf-84950d"></a> 最终 kernel 类型 `UnderlyingKernel` 在此特化采用 `GetUnderlyingKernel_t<ImplicitGemmKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/implicit_gemm_convolution.h#L56)

<a id="type-8c59e860481db9"></a> **`ImplicitGemmConvolution`**。

<a id="type-8c59e860481db9-53ecb4"></a> 最终 kernel 类型 `UnderlyingKernel` 在此特化采用 `ImplicitGemmKernel_`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/device/implicit_gemm_convolution.h#L55)

<a id="type-b2f4af1d3141b2"></a> **`ImplicitGemmConvolution`**。

<a id="type-b2f4af1d3141b2-84950d"></a> 最终 kernel 类型 `UnderlyingKernel` 在此特化采用 `GetUnderlyingKernel_t<ImplicitGemmKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/device/implicit_gemm_convolution.h#L56)

<a id="type-59f39e7d56e216"></a> **`ImplicitGemmConvolution`**。

<a id="type-59f39e7d56e216-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L88)

<a id="type-59f39e7d56e216-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L108)

<a id="type-59f39e7d56e216-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L109)

<a id="type-59f39e7d56e216-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L110)

<a id="type-5be6c3ab5a9107"></a> **`ImplicitGemmConvolution`**。

<a id="type-5be6c3ab5a9107-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L88)

<a id="type-5be6c3ab5a9107-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L108)

<a id="type-5be6c3ab5a9107-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L109)

<a id="type-5be6c3ab5a9107-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L110)

<a id="type-9a25081271cea3"></a> **`ImplicitGemmConvolution`**。

<a id="type-9a25081271cea3-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L88)

<a id="type-9a25081271cea3-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L108)

<a id="type-9a25081271cea3-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L109)

<a id="type-9a25081271cea3-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L110)

<a id="type-bb328cb4f39b9b"></a> **`ImplicitGemmConvolutionFusion`**。

<a id="type-bb328cb4f39b9b-38a990"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L80)

<a id="type-bb328cb4f39b9b-07ec3b"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L81)

<a id="type-bb328cb4f39b9b-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L89)

<a id="type-bb328cb4f39b9b-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L108)

<a id="type-bb328cb4f39b9b-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L109)

<a id="type-bb328cb4f39b9b-6c9ed3"></a> 所引用的元素和地址布局 `TensorRefScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L110)

<a id="type-bb328cb4f39b9b-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L111)

<a id="type-52e630325a389f"></a> **`ImplicitGemmConvolutionFusion`**。

<a id="type-52e630325a389f-38a990"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L80)

<a id="type-52e630325a389f-07ec3b"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L81)

<a id="type-52e630325a389f-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L89)

<a id="type-52e630325a389f-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L108)

<a id="type-52e630325a389f-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L109)

<a id="type-52e630325a389f-6c9ed3"></a> 所引用的元素和地址布局 `TensorRefScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L110)

<a id="type-52e630325a389f-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L111)

<a id="type-4cd24ea7b2db99"></a> **`ImplicitGemmConvolutionFusion`**。

<a id="type-4cd24ea7b2db99-38a990"></a> 元素或操作数表示 `ElementScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L80)

<a id="type-4cd24ea7b2db99-07ec3b"></a> 坐标到存储偏移的映射 `LayoutScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L81)

<a id="type-4cd24ea7b2db99-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L89)

<a id="type-4cd24ea7b2db99-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L108)

<a id="type-4cd24ea7b2db99-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L109)

<a id="type-4cd24ea7b2db99-6c9ed3"></a> 所引用的元素和地址布局 `TensorRefScaleBias` 随 `Mma::IteratorScaleBias` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L110)

<a id="type-4cd24ea7b2db99-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L111)

<a id="type-48714e805cb786"></a> **`ImplicitGemmConvolutionStridedDgrad`**。

<a id="type-48714e805cb786-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L87)

<a id="type-48714e805cb786-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L107)

<a id="type-48714e805cb786-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L108)

<a id="type-48714e805cb786-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L109)

<a id="type-5517c65ccbb010"></a> **`ImplicitGemmConvolutionStridedDgrad`**。

<a id="type-5517c65ccbb010-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L87)

<a id="type-5517c65ccbb010-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L107)

<a id="type-5517c65ccbb010-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L108)

<a id="type-5517c65ccbb010-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L109)

<a id="type-10f109f2043cb1"></a> **`ImplicitGemmConvolutionStridedDgrad`**。

<a id="type-10f109f2043cb1-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L87)

<a id="type-10f109f2043cb1-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L107)

<a id="type-10f109f2043cb1-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L108)

<a id="type-10f109f2043cb1-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L109)

<a id="type-e470753e18aca6"></a> **`ImplicitGemmConvolutionWithAbsMax`**。

<a id="type-e470753e18aca6-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L90)

<a id="type-e470753e18aca6-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L110)

<a id="type-e470753e18aca6-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L111)

<a id="type-e470753e18aca6-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L112)

<a id="type-e470753e18aca6-e16ffa"></a> 张量引用将元素 `EpilogueOutputOp::ElementAuxOutput` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L113)

<a id="type-694a34e5dd68fb"></a> **`ImplicitGemmConvolutionWithAbsMax`**。

<a id="type-694a34e5dd68fb-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L90)

<a id="type-694a34e5dd68fb-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L110)

<a id="type-694a34e5dd68fb-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L111)

<a id="type-694a34e5dd68fb-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L112)

<a id="type-694a34e5dd68fb-e16ffa"></a> 张量引用将元素 `EpilogueOutputOp::ElementAuxOutput` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L113)

<a id="type-846e1177928388"></a> **`ImplicitGemmMultistage::copy_tiles_and_advance`**。

<a id="type-846e1177928388-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L147)

<a id="type-846e1177928388-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L148)

<a id="type-846e1177928388-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L149)

<a id="type-846e1177928388-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L150)

<a id="type-9e53c1e4a79ad6"></a> **`ImplicitGemmMultistage::copy_tiles_and_advance`**。

<a id="type-9e53c1e4a79ad6-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L147)

<a id="type-9e53c1e4a79ad6-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L148)

<a id="type-9e53c1e4a79ad6-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L149)

<a id="type-9e53c1e4a79ad6-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L150)

<a id="type-6c4671df9c829e"></a> **`ImplicitGemmMultistage::copy_tiles_and_advance`**。

<a id="type-6c4671df9c829e-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L147)

<a id="type-6c4671df9c829e-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L148)

<a id="type-6c4671df9c829e-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L149)

<a id="type-6c4671df9c829e-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_multistage.h#L150)

<a id="type-e4c9b40109912e"></a> **`ImplicitGemmPipelined::operator()`**。

<a id="type-e4c9b40109912e-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L141)

<a id="type-e4c9b40109912e-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L142)

<a id="type-3e4c4823585677"></a> **`ImplicitGemmPipelined::operator()`**。

<a id="type-3e4c4823585677-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L141)

<a id="type-3e4c4823585677-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L142)

<a id="type-7f8b2d19658405"></a> **`ImplicitGemmPipelined::operator()`**。

<a id="type-7f8b2d19658405-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L141)

<a id="type-7f8b2d19658405-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L142)

<a id="type-13eecddc2d0705"></a> **`InterleavedTestbedConv2d`**。

<a id="type-13eecddc2d0705-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L82)

<a id="type-13eecddc2d0705-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L88)

<a id="type-13eecddc2d0705-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_testbed_interleaved.h#L95)

<a id="type-251b65be6cd4b5"></a> **`IsLegacyEpiloguePolicy<Epilogue, cute::void_t<decltype(Epilogue::DispatchPolicy::FragmentSize)>>`**。

<a id="type-251b65be6cd4b5-dddfe0"></a> 回写路径 `EpiloguePolicy` 随 `Epilogue` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L218)

<a id="type-908732c38db025"></a> **`IsLegacyEpiloguePolicy<Epilogue, cute::void_t<decltype(Epilogue::DispatchPolicy::FragmentSize)>>`**。

<a id="type-908732c38db025-dddfe0"></a> 回写路径 `EpiloguePolicy` 随 `Epilogue` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L218)

<a id="type-6d712f9d1fd21e"></a> **`IsLegacyEpiloguePolicy<Epilogue, cute::void_t<decltype(Epilogue::DispatchPolicy::FragmentSize)>>`**。

<a id="type-6d712f9d1fd21e-dddfe0"></a> 回写路径 `EpiloguePolicy` 随 `Epilogue` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L218)

<a id="type-7b646eb982d408"></a> **`IsLegacyEpiloguePolicy<Epilogue, cute::void_t<decltype(Epilogue::DispatchPolicy::FragmentSize)>>`**。

<a id="type-7b646eb982d408-dddfe0"></a> 回写路径 `EpiloguePolicy` 随 `Epilogue` 的关联类型 `DispatchPolicy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L224)

<a id="type-15e6f37349496a"></a> **`Iterator::get_blocksize`**。

<a id="type-15e6f37349496a-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/ell_iterator.h#L55)

<a id="type-cc80e6b211a565"></a> **`Iterator::get_blocksize`**。

<a id="type-cc80e6b211a565-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/ell_iterator.h#L55)

<a id="type-3ee9e94b827012"></a> **`KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-3ee9e94b827012-b6c92e"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L908)

<a id="type-3ee9e94b827012-6467f4"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L909)

<a id="type-3ee9e94b827012-64a317"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L910)

<a id="type-3ee9e94b827012-5c7042"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L911)

<a id="type-ea13a5f44f9678"></a> **`KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-ea13a5f44f9678-b6c92e"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L890)

<a id="type-ea13a5f44f9678-6467f4"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L891)

<a id="type-ea13a5f44f9678-64a317"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L892)

<a id="type-ea13a5f44f9678-5c7042"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L893)

<a id="type-411e5d2e325608"></a> **`KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-411e5d2e325608-b6c92e"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L908)

<a id="type-411e5d2e325608-6467f4"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L909)

<a id="type-411e5d2e325608-64a317"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L910)

<a id="type-411e5d2e325608-5c7042"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L911)

<a id="type-e3725233b1273b"></a> **`KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-e3725233b1273b-b6c92e"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L890)

<a id="type-e3725233b1273b-6467f4"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L891)

<a id="type-e3725233b1273b-64a317"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L892)

<a id="type-e3725233b1273b-5c7042"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L893)

<a id="type-896e305406a113"></a> **`KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-896e305406a113-b6c92e"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L910)

<a id="type-896e305406a113-6467f4"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L911)

<a id="type-896e305406a113-64a317"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L912)

<a id="type-896e305406a113-5c7042"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L913)

<a id="type-519229a083e273"></a> **`KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-519229a083e273-b6c92e"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L890)

<a id="type-519229a083e273-6467f4"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L891)

<a id="type-519229a083e273-64a317"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L892)

<a id="type-519229a083e273-5c7042"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L893)

<a id="type-12641b0762f5cc"></a> **`KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`**。

<a id="type-12641b0762f5cc-bf8e4c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L135)

<a id="type-12641b0762f5cc-c2100c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L136)

<a id="type-12641b0762f5cc-ba4e84"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L137)

<a id="type-12641b0762f5cc-0bf9c2"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L138)

<a id="type-b99b958de10ab6"></a> **`KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`**。

<a id="type-b99b958de10ab6-bf8e4c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L135)

<a id="type-b99b958de10ab6-c2100c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L136)

<a id="type-b99b958de10ab6-ba4e84"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L137)

<a id="type-b99b958de10ab6-0bf9c2"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L138)

<a id="type-b8cc37825b6710"></a> **`KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`**。

<a id="type-b8cc37825b6710-bf8e4c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L135)

<a id="type-b8cc37825b6710-c2100c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L136)

<a id="type-b8cc37825b6710-ba4e84"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L137)

<a id="type-b8cc37825b6710-0bf9c2"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L138)

<a id="type-d5f4a111c30482"></a> **`KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`**。

<a id="type-d5f4a111c30482-bf8e4c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L135)

<a id="type-d5f4a111c30482-c2100c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L136)

<a id="type-d5f4a111c30482-ba4e84"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L137)

<a id="type-d5f4a111c30482-0bf9c2"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L138)

<a id="type-7797ef79e9949a"></a> **`KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`**。

<a id="type-7797ef79e9949a-bf8e4c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L135)

<a id="type-7797ef79e9949a-c2100c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L136)

<a id="type-7797ef79e9949a-ba4e84"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L137)

<a id="type-7797ef79e9949a-0bf9c2"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L138)

<a id="type-09048b6fb38538"></a> **`KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`**。

<a id="type-09048b6fb38538-bf8e4c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L135)

<a id="type-09048b6fb38538-c2100c"></a> 最终 kernel 类型 `KernelTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L136)

<a id="type-09048b6fb38538-ba4e84"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L137)

<a id="type-09048b6fb38538-0bf9c2"></a> 最终 kernel 类型 `KernelPtrArrayTmaWarpSpecializedPingpongFP8BlockScaledAccum` 在此特化采用 `KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L138)

<a id="type-973c5c08a640b3"></a> **`KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-973c5c08a640b3-dabcfe"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L888)

<a id="type-973c5c08a640b3-441ca6"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L889)

<a id="type-973c5c08a640b3-ffe0f2"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L890)

<a id="type-973c5c08a640b3-9f9181"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L891)

<a id="type-dea6f4c31d150f"></a> **`KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-dea6f4c31d150f-dabcfe"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L870)

<a id="type-dea6f4c31d150f-441ca6"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L871)

<a id="type-dea6f4c31d150f-ffe0f2"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L872)

<a id="type-dea6f4c31d150f-9f9181"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/dispatch_policy.hpp#L873)

<a id="type-d08e68ac6a59c1"></a> **`KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-d08e68ac6a59c1-dabcfe"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L888)

<a id="type-d08e68ac6a59c1-441ca6"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L889)

<a id="type-d08e68ac6a59c1-ffe0f2"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L890)

<a id="type-d08e68ac6a59c1-9f9181"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/dispatch_policy.hpp#L891)

<a id="type-4aef2e23794e0b"></a> **`KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-4aef2e23794e0b-dabcfe"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L870)

<a id="type-4aef2e23794e0b-441ca6"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L871)

<a id="type-4aef2e23794e0b-ffe0f2"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L872)

<a id="type-4aef2e23794e0b-9f9181"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/dispatch_policy.hpp#L873)

<a id="type-2c155dfd2bfb1b"></a> **`KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-2c155dfd2bfb1b-dabcfe"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L890)

<a id="type-2c155dfd2bfb1b-441ca6"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L891)

<a id="type-2c155dfd2bfb1b-ffe0f2"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L892)

<a id="type-2c155dfd2bfb1b-9f9181"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L893)

<a id="type-7abcf08399ec93"></a> **`KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103DisablePrefetch`**。

<a id="type-7abcf08399ec93-dabcfe"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L870)

<a id="type-7abcf08399ec93-441ca6"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L871)

<a id="type-7abcf08399ec93-ffe0f2"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L872)

<a id="type-7abcf08399ec93-9f9181"></a> 最终 kernel 类型 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103` 在此特化采用 `KernelTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs32Sm103TmaPrefetch`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/dispatch_policy.hpp#L873)

<a id="type-cfda6510b21dcf"></a> **`LayernormScaleBiasTransform`**。

<a id="type-cfda6510b21dcf-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L81)

<a id="type-cfda6510b21dcf-1e2e70"></a> 运算类型 `VarMeanOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L82)

<a id="type-cfda6510b21dcf-09fda6"></a> 运算类型 `GammaBetaOperand` 在此特化采用 `Array<T, MmaElements * MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L83)

<a id="type-e6b00be170aa62"></a> **`LayernormScaleBiasTransform`**。

<a id="type-e6b00be170aa62-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L81)

<a id="type-e6b00be170aa62-1e2e70"></a> 运算类型 `VarMeanOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L82)

<a id="type-e6b00be170aa62-09fda6"></a> 运算类型 `GammaBetaOperand` 在此特化采用 `Array<T, MmaElements * MmaScaleBiasPair>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L83)

<a id="type-dbd666a3a8b41c"></a> **`LayernormScaleBiasTransform`**。

<a id="type-dbd666a3a8b41c-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L81)

<a id="type-dbd666a3a8b41c-1e2e70"></a> 运算类型 `VarMeanOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L82)

<a id="type-dbd666a3a8b41c-09fda6"></a> 运算类型 `GammaBetaOperand` 在此特化采用 `Array<T, MmaElements * MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/layernorm_scale_bias_transform.h#L83)

<a id="type-80755c82807774"></a> **`LayoutDetailsB<TypeA, bfloat16_t, Arch, typename platform::enable_if<Arch::kMinComputeCapability >= 75>::type`**。

<a id="type-80755c82807774-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L58)

<a id="type-d3a8136e05199e"></a> **`LayoutDetailsB<TypeA, cutlass::float_e4m3_t, arch::Sm89>`**。

<a id="type-d3a8136e05199e-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L72)

<a id="type-142b6bba535e72"></a> **`LayoutDetailsB<TypeA, half_t, Arch, typename platform::enable_if<Arch::kMinComputeCapability >= 75>::type`**。

<a id="type-142b6bba535e72-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L49)

<a id="type-13ee58000a23cc"></a> **`LayoutDetailsB<TypeA, uint4b_t, Arch, typename platform::enable_if<Arch::kMinComputeCapability >= 75>::type`**。

<a id="type-13ee58000a23cc-2f8598"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTileInterleave<ThreadblockK, ColumnsInterleaved>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L107)

<a id="type-da19670653a612"></a> **`LayoutDetailsB<TypeA, uint8_t, Arch, typename platform::enable_if<Arch::kMinComputeCapability >= 75>::type`**。

<a id="type-da19670653a612-2f8598"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTileInterleave<ThreadblockK, ColumnsInterleaved>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h#L92)

<a id="type-ec5160d30790d9"></a> **`LeftSiLUAndMul`**。

<a id="type-ec5160d30790d9-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/45_dual_gemm/thread/left_silu_and_mul.h#L75)

<a id="type-112845126e71ae"></a> **`LeftSiLUAndMul`**。

<a id="type-112845126e71ae-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/45_dual_gemm/thread/left_silu_and_mul.h#L75)

<a id="type-ba3d0ad0fba1a6"></a> **`MM0`**。

<a id="type-ba3d0ad0fba1a6-6d60e4"></a> 矩阵乘加路径 `DefaultThreadblockMma` 随 `DefaultMma` 的关联类型 `ThreadblockMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L436)

<a id="type-ba3d0ad0fba1a6-a0578c"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename platform::conditional< kSingleValueIteration, typename MakeCustomMma<DefaultThreadblockMma, kMaxK>::Mma, DefaultThreadblockMma>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L437)

<a id="type-5a8540b7526b49"></a> **`MM1`**。

<a id="type-5a8540b7526b49-3e7a01"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MM0::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L525)

<a id="type-5a8540b7526b49-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L538)

<a id="type-5a8540b7526b49-fbcdf2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::PredicatedTileIterator< typename DefaultEpilogue::OutputTileIterator::ThreadMap, output_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L539)

<a id="type-5a8540b7526b49-261b7a"></a> 访问器类型与遍历方向 `OutputTileIteratorAccum` 在此特化采用 `typename epilogue::threadblock::PredicatedTileIterator< typename DefaultEpilogue::OutputTileIterator::ThreadMap, output_accum_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L543)

<a id="type-1f952f2b00ba86"></a> **`MMA_Atom<MMA_Traits<Args...>>`**。

<a id="type-1f952f2b00ba86-bab813"></a> 坐标到存储偏移的映射 `LayoutC_TV` 随 `Traits` 的关联类型 `CLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L66)

<a id="type-1f952f2b00ba86-35319c"></a> 坐标到存储偏移的映射 `LayoutA_TV` 随 `Traits` 的关联类型 `ALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L67)

<a id="type-1f952f2b00ba86-f03ad5"></a> 坐标到存储偏移的映射 `LayoutB_TV` 随 `Traits` 的关联类型 `BLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L68)

<a id="type-32b7344ae8a8ee"></a> **`MMA_Atom<MMA_Traits<MMAOperation, Args...>>`**。

<a id="type-32b7344ae8a8ee-ed4eae"></a> 矩阵原子类型 `MMA_Op` 在此特化采用 `MMAOperation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L52)

<a id="type-32b7344ae8a8ee-bab813"></a> 坐标到存储偏移的映射 `LayoutC_TV` 随 `Traits` 的关联类型 `CLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L64)

<a id="type-32b7344ae8a8ee-35319c"></a> 坐标到存储偏移的映射 `LayoutA_TV` 随 `Traits` 的关联类型 `ALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L65)

<a id="type-32b7344ae8a8ee-f03ad5"></a> 坐标到存储偏移的映射 `LayoutB_TV` 随 `Traits` 的关联类型 `BLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L66)

<a id="type-68c2ba0b7ae652"></a> **`MMA_Atom<MMA_Traits<MMAOperation, Args...>>`**。

<a id="type-68c2ba0b7ae652-ed4eae"></a> 矩阵原子类型 `MMA_Op` 在此特化采用 `MMAOperation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L52)

<a id="type-68c2ba0b7ae652-bab813"></a> 坐标到存储偏移的映射 `LayoutC_TV` 随 `Traits` 的关联类型 `CLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L64)

<a id="type-68c2ba0b7ae652-35319c"></a> 坐标到存储偏移的映射 `LayoutA_TV` 随 `Traits` 的关联类型 `ALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L65)

<a id="type-68c2ba0b7ae652-f03ad5"></a> 坐标到存储偏移的映射 `LayoutB_TV` 随 `Traits` 的关联类型 `BLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L66)

<a id="type-a6c68351f8a027"></a> **`MQALogitsSharedStorage`**。

<a id="type-a6c68351f8a027-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/layout/mqa_logits.cuh#L15)

<a id="type-2bdd7fc4b6214d"></a> **`MakeCustomMma`**。

<a id="type-2bdd7fc4b6214d-c85502"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::threadblock::CustomMmaPipelined< Shape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, Policy>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma.h#L115)

<a id="type-70c14c9616ee47"></a> **`MakeCustomMma`**。

<a id="type-70c14c9616ee47-c85502"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::threadblock::CustomMmaPipelined< Shape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, Policy>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma.h#L115)

<a id="type-a8344c5d16a838"></a> **`MakeTensor::operator()`**。条件 `条件分支 (has_dereference<Arg0>::value)，前项的 else 分支，条件分支 (sizeof...(Args) == 0 && is_layout<Arg0>::value)`。

<a id="type-a8344c5d16a838-f815e8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `Arg0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L374)

<a id="type-423f5ceabf3c5d"></a> **`MakeTensor::operator()`**。条件 `条件分支 (has_dereference<Arg0>::value)，前项的 else 分支，条件分支 (sizeof...(Args) == 0 && is_layout<Arg0>::value)`。

<a id="type-423f5ceabf3c5d-f815e8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `Arg0`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L374)

<a id="type-7c6c079181e81e"></a> **`MakeTensor::operator()`**。条件 `条件分支 (has_dereference<Arg0>::value)，前项的 else 分支，条件分支 (sizeof...(Args) == 0 && is_layout<Arg0>::value)，前项的 else 分支`。

<a id="type-7c6c079181e81e-a819d6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `decltype(make_layout(arg0, args...))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L379)

<a id="type-2283f36d535af0"></a> **`MakeTensor::operator()`**。条件 `条件分支 (has_dereference<Arg0>::value)，前项的 else 分支，条件分支 (sizeof...(Args) == 0 && is_layout<Arg0>::value)，前项的 else 分支`。

<a id="type-2283f36d535af0-a819d6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `decltype(make_layout(arg0, args...))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L379)

<a id="type-ce05a98b97be02"></a> **`MatmulDOIVJ`**。

<a id="type-ce05a98b97be02-e677fd"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `accum_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L464)

<a id="type-ce05a98b97be02-2224f0"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename MakeCustomMma<typename DefaultGemm::Mma, kMaxK>::Mma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L501)

<a id="type-ce05a98b97be02-6b3a71"></a> 回写路径 `BiasGradEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L509)

<a id="type-b51712c4eab14e"></a> **`MatmulGradK`**。

<a id="type-b51712c4eab14e-0af6f3"></a> 矩阵乘加路径 `DefaultMmaFromSmemN` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MatmulQK::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L608)

<a id="type-b51712c4eab14e-70b239"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename platform::conditional< DefaultMmaFromSmemT::kIsTransposedA, DefaultMmaFromSmemT, DefaultMmaFromSmemN>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L621)

<a id="type-b51712c4eab14e-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L631)

<a id="type-b51712c4eab14e-cfc243"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::MakePrefetchableIterator< typename DefaultEpilogue::OutputTileIterator>::Iterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L632)

<a id="type-b51712c4eab14e-fb93b8"></a> tile 的表示 `AccumTileGmem` 在此特化采用 `GmemTile<typename Mma::FragmentC, (int)kNumThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L635)

<a id="type-c58995f01b30ff"></a> **`MatmulGradQ`**。

<a id="type-c58995f01b30ff-0c5f37"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MatmulDOIVJ::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L556)

<a id="type-c58995f01b30ff-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L568)

<a id="type-c58995f01b30ff-cfc243"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::MakePrefetchableIterator< typename DefaultEpilogue::OutputTileIterator>::Iterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L569)

<a id="type-c58995f01b30ff-fb93b8"></a> tile 的表示 `AccumTileGmem` 在此特化采用 `GmemTile<typename Mma::FragmentC, (int)kNumThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L572)

<a id="type-010a27227d8faf"></a> **`MatmulGradV`**。

<a id="type-010a27227d8faf-9352e5"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MatmulQK::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, kApplyDropout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L434)

<a id="type-010a27227d8faf-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L447)

<a id="type-010a27227d8faf-cfc243"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::MakePrefetchableIterator< typename DefaultEpilogue::OutputTileIterator>::Iterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L448)

<a id="type-010a27227d8faf-fb93b8"></a> tile 的表示 `AccumTileGmem` 在此特化采用 `GmemTile<typename Mma::FragmentC, (int)kNumThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L451)

<a id="type-0e9641a2a99598"></a> **`MatmulQK`**。

<a id="type-0e9641a2a99598-d90ac5"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename MakeCustomMma<typename DefaultMma::ThreadblockMma, kMaxK>::Mma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L352)

<a id="type-a180c25c43e3b1"></a> **`Matrix`**。

<a id="type-a180c25c43e3b1-5fb0d9"></a> 张量引用将元素 `Element` 与实际布局 `kRank` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/thread/matrix.h#L95)

<a id="type-b18be459d9e3b2"></a> **`Matrix`**。

<a id="type-b18be459d9e3b2-5fb0d9"></a> 张量引用将元素 `Element` 与实际布局 `kRank` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/thread/matrix.h#L95)

<a id="type-c4af4c8662d88a"></a> **`Matrix<Element_, 1, 2>`**。

<a id="type-c4af4c8662d88a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix.h#L76)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
