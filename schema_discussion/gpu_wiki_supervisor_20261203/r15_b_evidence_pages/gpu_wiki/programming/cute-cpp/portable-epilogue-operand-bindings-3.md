# PORTABLE epilogue · 操作数、布局与 tile 的绑定（3）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-65a9215b795e5b9e"></a> `LinearCombinationPerChannelScalingBiasElementwise`。偏置元素采用 `ElementVector`；D 元素采用 `ElementOutput`；输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_bias_elementwise.h，521 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L521-L556)

<a id="binding-414c8619468b4cbe"></a> `LinearCombinationPerChannelScalingBiasElementwise`。偏置元素采用 `ElementVector`；D 元素采用 `ElementOutput`；输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_bias_elementwise.h，536 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L536-L571)

<a id="binding-bdb72328101eb6b1"></a> `LinearCombinationPerChannelScalingBiasElementwise`。偏置元素采用 `ElementVector`；D 元素采用 `ElementOutput`；输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_bias_elementwise.h，521 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L521-L556)

<a id="binding-5316270e2b7e269a"></a> `LinearCombinationBiasRelu`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_bias_relu.h，371 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L371)

<a id="binding-551bc6c5b0996abc"></a> `LinearCombinationBiasRelu`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_bias_relu.h，371 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_relu.h#L371)

<a id="binding-dbff92a1041303e1"></a> `FastLinearCombinationClamp`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_clamp.h，497 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_clamp.h#L497-L498)

<a id="binding-165552621267b39b"></a> `FastLinearCombinationClamp`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_clamp.h，497 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_clamp.h#L497-L498)

<a id="binding-de28d0435de64af3"></a> `LinearCombinationClamp`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_clamp.h，298 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_clamp.h#L298-L299)

<a id="binding-4106151be865f2a9"></a> `LinearCombinationClamp`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_clamp.h，298 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_clamp.h#L298-L299)

<a id="binding-51b35378136ee173"></a> `LinearCombinationDGelu`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_dgelu.h，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L73)

<a id="binding-558208ee664575ef"></a> `LinearCombinationDGelu`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_dgelu.h，73 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L73)

<a id="binding-262414ff9c2622f7"></a> `LinearCombinationDRelu`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_drelu.h，70 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_drelu.h#L70)

<a id="binding-c992d8819a1fe446"></a> `LinearCombinationDRelu`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_drelu.h，70 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_drelu.h#L70)

<a id="binding-1a70132ffc446a0e"></a> `LinearCombinationDReluConditionalBits`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_drelu.h，257 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_drelu.h#L257)

<a id="binding-4f432ca1100e2404"></a> `LinearCombinationDReluConditionalBits`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_drelu.h，257 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_drelu.h#L257)

<a id="binding-9772b5c51231e6e1"></a> `LinearCombinationRelu <ElementOutput_, Count, int, float, Scale, Round>`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_relu.h，313 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu.h#L313-L314)

<a id="binding-3cfdfd35672280bd"></a> `LinearCombinationRelu <ElementOutput_, Count, int, float, Scale, Round>`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_relu.h，313 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu.h#L313-L314)

<a id="binding-682a780bf799f773"></a> `LinearCombinationRelu0 <ElementOutput_, Count, int, float, Scale, Round>`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_relu0.h，300 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu0.h#L300-L301)

<a id="binding-6fe14a8008f3735f"></a> `LinearCombinationRelu0 <ElementOutput_, Count, int, float, Scale, Round>`。累加元素采用 `int`；计算元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_relu0.h，300 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu0.h#L300-L301)

<a id="binding-f856955f7536771a"></a> `LinearCombinationResidualBlock`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_residual_block.h，62 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L62-L188)

<a id="binding-f3168aec813c6cdd"></a> `LinearCombinationResidualBlock`。输出元素采用 `ElementC_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_residual_block.h，62 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L62-L188)

<a id="binding-46fece3413e8c3e1"></a> `LinearCombinationTensorBroadcast`。C 元素采用 `ElementSource_`；D 元素采用 `ElementOutput_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_tensor_broadcast.hpp，124 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L124-L125)

<a id="binding-6450519d086d0a11"></a> `LinearCombinationTensorBroadcast`。C 元素采用 `ElementSource_`；D 元素采用 `ElementOutput_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_tensor_broadcast.hpp，124 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L124-L125)

<a id="binding-2187151462f2dcc8"></a> `LinearCombinationWithElementwise`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_with_elementwise.h，73 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L73)

<a id="binding-8501db9d5bd83b3b"></a> `LinearCombinationWithElementwise`。输出元素采用 `ElementSource_`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [linear_combination_with_elementwise.h，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L73)

<a id="binding-b1f17d1b146ac60c"></a> `DefaultEpilogueComplexTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_complex_tensor_op.h，103 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L103-L191)

<a id="binding-dd6f415c1c476d2b"></a> `DefaultEpilogueComplexTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_complex_tensor_op.h，103 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L103-L191)

<a id="binding-43f97cc416240079"></a> `DefaultEpilogueComplexTensorOpBlas3`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_complex_tensor_op_blas3.h，107 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L107-L199)

<a id="binding-7ad7478af35832f8"></a> `DefaultEpilogueComplexTensorOpBlas3`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_complex_tensor_op_blas3.h，107 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L107-L199)

<a id="binding-f1abd49c1e4e6bfd"></a> `DefaultDirectConvEpilogueSimt`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`；warp tile采用 `typename WarpMmaSimt::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，357 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L357-L366)

<a id="binding-326436103179943e"></a> `DefaultDirectConvEpilogueSimt`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`；warp tile采用 `typename WarpMmaSimt::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，357 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L357-L366)

<a id="binding-21e24b60b5a0bd77"></a> `DefaultEpilogueSimt`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，105 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L105-L107)

<a id="binding-dc8825594c73efb2"></a> `DefaultEpilogueSimt`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，105 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L105-L107)

<a id="binding-7e76953f553e973a"></a> `DefaultEpilogueSimtAffineRankN`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，282 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L282-L284)

<a id="binding-43ff607102ac79be"></a> `DefaultEpilogueSimtAffineRankN`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，282 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L282-L284)

<a id="binding-be2dd50c06d897bd"></a> `DefaultEpilogueSimtStridedDgrad`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，203 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L203-L205)

<a id="binding-02e73b997fe85e0d"></a> `DefaultEpilogueSimtStridedDgrad`。累加元素采用 `typename WarpMmaSimt::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaSimt::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_simt.h，203 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L203-L205)

<a id="binding-91682d6479cdca03"></a> `DefaultEpilogueTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，534 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L534-L536)

<a id="binding-42e8a791324d31d8"></a> `DefaultEpilogueTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，534 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L534-L536)

<a id="binding-cf0c16d8b357777c"></a> `DefaultEpilogueTensorOpAffineRankN`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，734 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L734-L736)

<a id="binding-9dfb994fdb31c009"></a> `DefaultEpilogueTensorOpAffineRankN`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，734 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L734-L736)

<a id="binding-60e678e4225baefb"></a> `DefaultEpilogueTensorOpStridedDgrad`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，643 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L643-L645)

<a id="binding-5a5b8edf84cc9e7a"></a> `DefaultEpilogueTensorOpStridedDgrad`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，643 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L643-L645)

<a id="binding-0485cd8df5fe3c74"></a> `DefaultInterleavedConvEpilogue`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_epilogue_tensor_op.h，866 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L866-L867)

<a id="binding-f008d8652494586f"></a> `DefaultInterleavedConvEpilogue`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_epilogue_tensor_op.h，866 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L866-L867)

<a id="binding-8f2d3a387f409584"></a> `DefaultInterleavedEpilogueTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，820 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L820-L822)

<a id="binding-fc860edca6e938d0"></a> `DefaultInterleavedEpilogueTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op.h，820 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L820-L822)

<a id="binding-e649443a3cfe37f5"></a> `DefaultIteratorsTensorOp`。下列对应各自行号的局部作用域。输出元素采用 `float_e4m3_t`（源 394 行）；输出元素采用 `float_e5m2_t`（源 461 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_epilogue_tensor_op.h，394 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L394-L461)

<a id="binding-b7dac93270f7f96d"></a> `DefaultIteratorsTensorOp`。下列对应各自行号的局部作用域。输出元素采用 `float_e4m3_t`（源 394 行）；输出元素采用 `float_e5m2_t`（源 461 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_epilogue_tensor_op.h，394 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op.h#L394-L461)

<a id="binding-6fa165f08908216c"></a> `DefaultEpilogueTensorOpBlas3`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op_blas3.h，100 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L100-L102)

<a id="binding-8e0113d61b2b9500"></a> `DefaultEpilogueTensorOpBlas3`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_tensor_op_blas3.h，100 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_tensor_op_blas3.h#L100-L102)

<a id="binding-5f3ab79073977bfb"></a> `DefaultEpilogueVoltaTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，97 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L97-L99)

<a id="binding-9f89aa56571991fe"></a> `DefaultEpilogueVoltaTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，97 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L97-L99)

<a id="binding-9bbc6cc91aa3d19d"></a> `DefaultEpilogueVoltaTensorOpAffineRankN`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，266 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L266-L268)

<a id="binding-42d3f9e1a27d6023"></a> `DefaultEpilogueVoltaTensorOpAffineRankN`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，266 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L266-L268)

<a id="binding-1d9bbe18e5fbf61c"></a> `DefaultEpilogueVoltaTensorOpStridedDgrad`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，182 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L182-L184)

<a id="binding-0c388e48ce446a8a"></a> `DefaultEpilogueVoltaTensorOpStridedDgrad`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_volta_tensor_op.h，182 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_volta_tensor_op.h#L182-L184)

<a id="binding-a10bd3a9acbce393"></a> `DefaultEpilogueWmmaTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_wmma_tensor_op.h，95 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_wmma_tensor_op.h#L95-L97)

<a id="binding-263f7df999f8dc42"></a> `DefaultEpilogueWmmaTensorOp`。累加元素采用 `typename WarpMmaTensorOp::ElementC`；输出元素采用 `typename OutputOp::ElementOutput`；C 的存储布局采用 `typename WarpMmaTensorOp::LayoutC`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_epilogue_wmma_tensor_op.h，95 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_wmma_tensor_op.h#L95-L97)

<a id="binding-83d43d720b65635b"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>`。累加元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_thread_map_volta_tensor_op.h，164 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L164)

<a id="binding-9133da2a2889f974"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>`。累加元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_thread_map_volta_tensor_op.h，164 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L164)

<a id="binding-59c0c1f44c172e4d"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>::Detail`。形状采用 `epilogue::threadblock::OutputTileShape< ThreadblockShape::kN, 4, 4, WarpCount::kM, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_thread_map_volta_tensor_op.h，190 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L190)

<a id="binding-b1cfa111535385c1"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, float>::Detail`。形状采用 `epilogue::threadblock::OutputTileShape< ThreadblockShape::kN, 4, 4, WarpCount::kM, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_thread_map_volta_tensor_op.h，190 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L190)

<a id="binding-428fb0db2f364938"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>`。累加元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_thread_map_volta_tensor_op.h，83 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L83)

<a id="binding-9537591e12fc121c"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>`。累加元素采用 `half_t`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [default_thread_map_volta_tensor_op.h，83 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L83)

<a id="binding-36c13a4e603f9113"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>::Detail`。形状采用 `epilogue::threadblock::OutputTileShape< ThreadblockShape::kN, 4, 4, WarpCount::kM, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_thread_map_volta_tensor_op.h，109 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L109)

<a id="binding-13918fa058a4ed9c"></a> `DefaultThreadMapVoltaTensorOp< ThreadblockShape_, WarpShape_, PartitionsK, ElementOutput_, ElementsPerAccess, half_t>::Detail`。形状采用 `epilogue::threadblock::OutputTileShape< ThreadblockShape::kN, 4, 4, WarpCount::kM, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_thread_map_volta_tensor_op.h，109 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_thread_map_volta_tensor_op.h#L109)

<a id="binding-a8d55594aa31ef04"></a> `DirectStoreEpilogueIterator`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [direct_store_epilogue_iterator.h，77 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L77)

<a id="binding-f378d62db374a7d7"></a> `DirectStoreEpilogueIterator`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [direct_store_epilogue_iterator.h，77 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/direct_store_epilogue_iterator.h#L77)

<a id="binding-728c1a72c6adec7b"></a> `Epilogue`。累加元素采用 `typename WarpMmaOperator::ElementC`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue.h，142 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue.h#L142-L148)

<a id="binding-3d5d366924abfa79"></a> `Epilogue`。累加元素采用 `typename WarpMmaOperator::ElementC`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue.h，141 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue.h#L141-L147)

<a id="binding-5990b8642b2d0e6b"></a> `Epilogue`。累加元素采用 `typename WarpMmaOperator::ElementC`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue.h，140 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/threadblock/epilogue.h#L140-L146)

<a id="binding-382215e9c1f808f1"></a> `Epilogue`。累加元素采用 `typename WarpMmaOperator::ElementC`；输出元素采用 `typename OutputTileIterator::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue.h，140 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue.h#L140-L146)

<a id="binding-a0c927e8e86277af"></a> `EpilogueBase`。累加元素采用 `typename AccumulatorTile::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_base.h，120 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_base.h#L120)

<a id="binding-00c1c1087c3bd660"></a> `EpilogueBase`。累加元素采用 `typename AccumulatorTile::Element`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_base.h，122 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_base.h#L122)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
