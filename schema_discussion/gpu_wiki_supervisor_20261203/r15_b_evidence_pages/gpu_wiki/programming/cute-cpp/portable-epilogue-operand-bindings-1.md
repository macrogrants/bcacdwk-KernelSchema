# PORTABLE epilogue · 操作数、布局与 tile 的绑定（1）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-5a74e89b696f73a4"></a> `ImplicitGemmConvolutionWithFusedEpilogue`。目标架构采用 `typename WarpMmaOperator::ArchTag`；A 元素采用 `typename Mma::IteratorA::Element`；累加元素采用 `typename EpilogueOutputOp::ElementAccumulator`；B 元素采用 `typename Mma::IteratorB::Element`；C 元素采用 `typename EpilogueOutputOp::ElementOutput`；计算元素采用 `typename EpilogueOutputOp::ElementCompute`；epilogue 的输出运算采用 `typename Epilogue::OutputOp`；单条指令形状采用 `typename ArchMmaOperator::Shape`；A 的存储布局采用 `typename Mma::IteratorA::Layout`；B 的存储布局采用 `typename Mma::IteratorB::Layout`；C 的存储布局采用 `LayoutA`；CTA tile采用 `typename Mma::Shape`；warp tile采用 `typename WarpMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [implicit_gemm_convolution_with_fused_epilogue.h，71 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_with_fused_epilogue.h#L71-L97)

<a id="binding-55bd3e0440c62158"></a> `DefaultEpilogue`。累加元素采用 `typename ThreadEpilogueOp::ElementAccumulator`；C 元素采用 `typename ThreadEpilogueOp::ElementC`；计算元素采用 `typename ThreadEpilogueOp::ElementCompute`；D 元素采用 `typename ThreadEpilogueOp::ElementD`；输出元素采用 `typename ThreadEpilogueOp::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_epilogue.hpp，70 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L70-L76)

<a id="binding-d655dcfbd448859c"></a> `EpilogueTensorBroadcast`。累加元素采用 `typename ThreadEpilogueOp::ElementAccumulator`；偏置元素采用 `typename ThreadEpilogueOp::ElementBias`；C 元素采用 `typename ThreadEpilogueOp::ElementC`；计算元素采用 `typename ThreadEpilogueOp::ElementCompute`；D 元素采用 `typename ThreadEpilogueOp::ElementD`；输出元素采用 `typename ThreadEpilogueOp::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_tensor_broadcast.hpp，84 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L84-L91)

<a id="binding-e748320cb9d30ed6"></a> `FusionCallbacksTraits`。计算元素采用 void（此别名无该类型的值）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [callbacks.hpp，65 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/callbacks.hpp#L65)

<a id="binding-a6b72d4d8ea75c89"></a> `FusionCallbacksTraits< FusionCallbacks<DispatchPolicy_, Operation_, CtaTile_MNK_, EpilogueTile_MN_, Args...> >`。计算元素采用 `typename Operation::ElementCompute`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [callbacks.hpp，82 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/callbacks.hpp#L82)

<a id="binding-a4cff392e94cf9cb"></a> `FusionOperation`。偏置元素采用 void（此别名无该类型的值）；计算元素采用 void（此别名无该类型的值）；输出元素采用 void（此别名无该类型的值）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [operations.hpp，51 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/operations.hpp#L51-L61)

<a id="binding-7a9342eb46a3d0d5"></a> `Convert`。计算元素采用 `ElementAccumulator_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [conversion_op.h，64 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/conversion_op.h#L64)

<a id="binding-3a9ba7cc3cb9fb32"></a> `LinearCombination`。C 元素采用 `ElementSource_`；D 元素采用 `ElementOutput_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination.h，76 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination.h#L76-L353)

<a id="binding-c8db144e740e33d5"></a> `LinearCombinationBiasElementwise`。偏置元素采用 `ElementVector`；输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_bias_elementwise.h，85 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L85-L110)

<a id="binding-6da137f348977f4d"></a> `LinearCombinationBiasRelu`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_bias_relu.h，371 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L371)

<a id="binding-78181d2d719b1395"></a> `FastLinearCombinationClamp`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_clamp.h，508 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L508-L509)

<a id="binding-8239d32a6251ac48"></a> `LinearCombinationClamp`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_clamp.h，298 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L298-L299)

<a id="binding-ee48207bb4bcbe02"></a> `LinearCombinationDGelu`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_dgelu.h，73 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L73)

<a id="binding-c9488e5cc4cf43b2"></a> `LinearCombinationDRelu`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_drelu.h，70 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_drelu.h#L70)

<a id="binding-b9ba1e47150a6f20"></a> `LinearCombinationDReluConditionalBits`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_drelu.h，257 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_drelu.h#L257)

<a id="binding-86c9b4999c79ed5c"></a> `LinearCombinationRelu <ElementOutput_, Count, int, float, Scale, Round>`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_relu.h，313 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu.h#L313-L314)

<a id="binding-d59a75a80ef877dd"></a> `LinearCombinationRelu0 <ElementOutput_, Count, int, float, Scale, Round>`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_relu0.h，300 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu0.h#L300-L301)

<a id="binding-785fc52db878043f"></a> `LinearCombinationResidualBlock`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_residual_block.h，62 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L62-L188)

<a id="binding-c8d32927e87d8df6"></a> `LinearCombinationTensorBroadcast`。C 元素采用 `ElementSource_`；D 元素采用 `ElementOutput_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_tensor_broadcast.hpp，124 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L124-L125)

<a id="binding-e2929bd574275fdb"></a> `LinearCombinationWithElementwise`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_with_elementwise.h，73 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L73)

<a id="binding-4e4878378f2e981f"></a> `DefaultEpilogueComplexTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_complex_tensor_op.h，103 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L103-L191)

<a id="binding-23b0a2381e665281"></a> `DefaultEpilogueComplexTensorOpBlas3`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_complex_tensor_op_blas3.h，107 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L107-L199)

<a id="binding-74941af2e42adc25"></a> `DefaultDirectConvEpilogueSimt`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`；warp tile采用 `typename WarpMmaSimt::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，336 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L336-L345)

<a id="binding-e79a0d743658222b"></a> `DefaultEpilogueSimt`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，102 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L102-L104)

<a id="binding-b2fef084ca4b3281"></a> `DefaultEpilogueSimtAffineRankN`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，261 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L261-L263)

<a id="binding-f0c3bf29b981df90"></a> `DefaultEpilogueSimtStridedDgrad`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，182 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L182-L184)

<a id="binding-48bc2c747601b76b"></a> `DefaultEpilogueTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，493 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L493-L495)

<a id="binding-d26dae3058fc5586"></a> `DefaultEpilogueTensorOpAffineRankN`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，678 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L678-L680)

<a id="binding-24f11fb68654ae7c"></a> `DefaultEpilogueTensorOpStridedDgrad`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，587 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L587-L589)

<a id="binding-983ddbf03cce908a"></a> `DefaultInterleavedConvEpilogue`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_epilogue_tensor_op.h，810 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L810-L811)

<a id="binding-bd79599b14769d12"></a> `DefaultInterleavedEpilogueTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，764 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L764-L766)

<a id="binding-c1be4123311e972a"></a> `DefaultIteratorsTensorOp`。下列对应各自行号的局部作用域。输出元素采用 `float_e4m3_t`（源 355 行）；输出元素采用 `float_e5m2_t`（源 422 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_epilogue_tensor_op.h，355 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L355-L422)

<a id="binding-40a3f1bd7a296d2a"></a> `DefaultEpilogueTensorOpBlas3`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op_blas3.h，100 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L100-L102)

<a id="binding-74acc295441c8fbc"></a> `DefaultEpilogueVoltaTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，97 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L97-L99)

<a id="binding-f1546e515120c8ad"></a> `DefaultEpilogueVoltaTensorOpAffineRankN`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，266 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L266-L268)

<a id="binding-fcd87492b8c0d623"></a> `DefaultEpilogueVoltaTensorOpStridedDgrad`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，182 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L182-L184)

<a id="binding-9571b0cb5132f096"></a> `DefaultEpilogueWmmaTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_wmma_tensor_op.h，95 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_wmma_tensor_op.h#L95-L97)

<a id="binding-c1379022c1f69bd1"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>`。累加元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_thread_map_volta_tensor_op.h，164 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L164)

<a id="binding-b042046e6b5a8faa"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>::Detail`。形状采用 `epilogue::threadblock::OutputTileShape< ThreadblockShape::kN, 4, 4, WarpCount::kM, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_thread_map_volta_tensor_op.h，190 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L190)

<a id="binding-73f162c5c456c633"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>`。累加元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_thread_map_volta_tensor_op.h，83 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L83)

<a id="binding-b52e98fbb5ecead1"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>::Detail`。形状采用 `epilogue::threadblock::OutputTileShape< ThreadblockShape::kN, 4, 4, WarpCount::kM, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_thread_map_volta_tensor_op.h，109 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L109)

<a id="binding-46dbfa60c71c3032"></a> `DirectStoreEpilogueIterator`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [direct_store_epilogue_iterator.h，77 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L77)

<a id="binding-b037961adb69107d"></a> `Epilogue`。累加元素采用 `typename WarpMmaOperator::ElementC`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue.h，145 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue.h#L145-L151)

<a id="binding-bd65653b91106a8f"></a> `EpilogueBase`。累加元素采用 `typename AccumulatorTile::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_base.h，126 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base.h#L126)

<a id="binding-1eb98f6fb0279077"></a> `EpilogueBase::SharedStorage`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape< WarpCount::kM * WarpTileIterator::Shape::kRow * WarpCount::kK, WarpCount::kN * WarpTileIterator::Shape::kColumn >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_base.h，148 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base.h#L148-L157)

<a id="binding-bed9049831811bc9"></a> `EpilogueBaseStreamK`。累加元素采用 `typename WarpMmaOperator::ElementC`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_base_streamk.h，75 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_base_streamk.h#L75)

<a id="binding-5c1d16c8ca43816b"></a> `EpilogueDepthwise`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_depthwise.h，74 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L74-L95)

<a id="binding-6cfe333f973517a8"></a> `EpilogueDepthwise::SharedStorage`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape<ThreadBlockOutputShape::kNHW, ThreadBlockOutputShape::kC>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_depthwise.h，139 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_depthwise.h#L139-L148)

<a id="binding-8b331cd2c860d4f8"></a> `EpilogueDirectStore::operator()`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator_::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_direct_store.h，75 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L75-L93)

<a id="binding-3f784b1f478e87ba"></a> `EpilogueGemmKReduction`。warp tile采用 `typename WarpMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_gemm_k_reduction.h，85 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_gemm_k_reduction.h#L85)

<a id="binding-0401d71670a632a3"></a> `EpiloguePlanarComplex::SharedStorage::operator()`。元素类型采用 `typename WarpTileIterator::Element`；形状采用 `MatrixShape< WarpCount::kM * WarpTileIterator::Shape::kRow * WarpCount::kK, WarpCount::kN * WarpTileIterator::Shape::kColumn >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_planar_complex.h，148 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L148-L157)

<a id="binding-854998572d6e4c5d"></a> `EpiloguePlanarComplex::operator()`。累加元素采用 `typename WarpTileIterator::Element`；输出元素采用 `typename OutputTileIterator::Element`；warp tile采用 `typename WarpMmaOperator::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_planar_complex.h，106 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L106-L131)

<a id="binding-8aaa633925efbc5d"></a> `EpilogueVisitorSoftmax`。输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_visitor_with_softmax.h，77 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L77)

<a id="binding-a6ba6ed7b91c0f3a"></a> `EpilogueWithBroadcast`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_broadcast.h，260 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L260-L1049)

<a id="binding-042ffa8db03833b7"></a> `EpilogueWithBroadcastOpBase`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_broadcast.h，93 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L93)

<a id="binding-78c3f9896ede567e"></a> `EpilogueWithReduction`。累加元素采用 `typename WarpTileIterator::Element`；计算元素采用 `typename OutputOp::ElementCompute`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_reduction.h，133 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L133-L150)

<a id="binding-b42a5a32badf11bf"></a> `EpilogueFusedVisitorConcept`。累加元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor.h，58 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L58-L59)

<a id="binding-024a830110c94716"></a> `EpilogueWithVisitor`。累加元素采用 `typename WarpTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor.h，206 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L206)

<a id="binding-af2f920eddf182c4"></a> `EpilogueWithVisitorCallbacks`。累加元素采用 `typename WarpTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor_callbacks.h，121 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L121)

<a id="binding-61da1ecd2d7c23c0"></a> `EpilogueWithVisitorCallbacks::OutputOp`。累加元素采用 `ElementAccumulator`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_visitor_callbacks.h，124 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L124)

<a id="binding-3fb9624f9623ef99"></a> `EpilogueWorkspace`。C 元素采用 `typename FragmentC::value_type`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_workspace.h，75 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_workspace.h#L75)

<a id="binding-184f84da89445fd8"></a> `OutputTileThreadLayout`。形状采用 `typename Base::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [visitor_2x.hpp，367 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L367)

<a id="binding-bb13901290ae9e7d"></a> `TopologicalVisitor2x::Callbacks::visit`。输出元素采用 `typename decltype(frg_output)::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [visitor_2x.hpp，262 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L262)

<a id="binding-e3a3c68401279337"></a> `InterleavedEpilogue`。累加元素采用 `typename AccumulatorTile::Element`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [interleaved_epilogue.h，110 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/interleaved_epilogue.h#L110-L113)

<a id="binding-b6da6f48c1c45ae2"></a> `InterleavedConvPredicatedTileIterator`。张量坐标类型采用 `Tensor4DCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，1077 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L1077)

<a id="binding-747eb0d1873a79cd"></a> `InterleavedPredicatedTileIterator`。张量坐标类型采用 `layout::PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.h，803 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L803)

<a id="binding-a406b03918d6cbff"></a> `PredicatedTileIterator`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.h，80 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L80-L90)

<a id="binding-77edb5b91d6245ac"></a> `PredicatedTileIteratorAffineRankN`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `typename Layout::TensorCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_affine.h，81 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L81-L92)

<a id="binding-9315743f25ac7f94"></a> `PredicatedTileIteratorAffineLayoutRankNParams`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator_affine_layout_params.h，54 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine_layout_params.h#L54)

<a id="binding-8e7e518534aa366c"></a> `PredicatedTileIteratorBlas3`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_blas3.h，78 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L78-L88)

<a id="binding-d10279178f85d68f"></a> `PredicatedTileIteratorDirectConv::set_tile_index`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_direct_conv.h，80 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L80-L92)

<a id="binding-e7290cbcc7626915"></a> `PredicatedTileIteratorPredicates`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_predicates.h，75 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L75-L85)

<a id="binding-bf862d8135bef8d1"></a> `PredicatedTileIteratorStridedDgrad`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator_strided_dgrad.h，77 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_strided_dgrad.h#L77-L87)

<a id="binding-5073342335d9f742"></a> `SharedLoadIterator::add_pointer_offset`。形状采用 `typename ThreadMap::TileShape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [shared_load_iterator.h，70 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator.h#L70-L80)

<a id="binding-3cc8242e5a45517a"></a> `SharedLoadIteratorMixed<ThreadMap_, Element_, 32, 16, 8, 8, false>`。形状采用 `typename ThreadMap::Shape`；张量坐标类型采用 `MatrixCoord`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [shared_load_iterator_mixed.h，92 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/shared_load_iterator_mixed.h#L92-L102)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
