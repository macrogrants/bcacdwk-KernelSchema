# PORTABLE reduce · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-c142428fefb873c0"></a> `ReduceSplitK`。累加元素采用 `typename ReductionKernel::ElementAccumulator`；输出元素采用 `typename ReductionKernel::ElementOutput`；形状采用 `typename ReductionKernel::Shape`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [reduce_split_k.h，55 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/reduce_split_k.h#L55-L61)

<a id="binding-6c7a8c0ae7f2534a"></a> `TensorReduction`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce.h，73 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce.h#L73)

<a id="binding-0de8d915a8296347"></a> `ReduceSplitK`。累加元素采用 `typename ReductionOp::ElementAccumulator`；输出元素采用 `typename OutputOp::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduce_split_k.h，71 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/reduce_split_k.h#L71-L72)

<a id="binding-7e2b5611e3d829a9"></a> `::TestAllReduction_NHWC_reduce_c`。输出元素采用 `typename TensorReduction::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，63 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L63)

<a id="binding-bfc1587362f081b0"></a> `Reduction_TensorReduce / nhwc_ALL_c_f32`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，456 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L456-L458)

<a id="binding-c383d096ea98b17c"></a> `Reduction_TensorReduce / nhwc_ALL_c_s32`。计算元素采用 `int`；输出元素采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，404 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L404-L406)

<a id="binding-b490a14a098f5590"></a> `Reduction_TensorReduce / nhwc_ANY_c_f32`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，430 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L430-L432)

<a id="binding-3e06f460521d43d7"></a> `Reduction_TensorReduce / nhwc_ANY_c_s32`。计算元素采用 `int`；输出元素采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，378 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L378-L380)

<a id="binding-b88a5215ab66f96b"></a> `Reduction_TensorReduce / nhwc_maximum_c_f32x4`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，326 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L326-L328)

<a id="binding-f75aca6f7eedb903"></a> `Reduction_TensorReduce / nhwc_minimum_c_f32x4`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，352 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L352-L354)

<a id="binding-ee395f65769dc22c"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x1`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，170 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L170-L172)

<a id="binding-ad2ffc8714692e1a"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x1_f16x1`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，196 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L196-L198)

<a id="binding-acd364a259770a8f"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x2`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，222 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L222-L224)

<a id="binding-22d806f0a906c0bd"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x2_f16x2`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，248 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L248-L250)

<a id="binding-f64c4d13bce2ab79"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x4`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，274 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L274-L276)

<a id="binding-1fd3826e26276d3c"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x4_f16x4`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_contiguous.cu，300 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L300-L302)

<a id="binding-4e560bb36c4ac84d"></a> `::TestAllReduction_NHWC_reduce_w`。元素类型采用 `int`；输出元素采用 `typename TensorReduction::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，67 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L67-L86)

<a id="binding-77107857406fc076"></a> `Reduction_TensorReduce / nhwc_ALL_w_f32`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，503 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L503-L505)

<a id="binding-3f5e1435ee530c9a"></a> `Reduction_TensorReduce / nhwc_ALL_w_s32`。计算元素采用 `int`；输出元素采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，451 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L451-L453)

<a id="binding-85b8ffc3740b86c0"></a> `Reduction_TensorReduce / nhwc_AND_w_s32`。计算元素采用 `unsigned`；输出元素采用 `unsigned`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，373 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L373-L375)

<a id="binding-56865439872b4712"></a> `Reduction_TensorReduce / nhwc_ANY_w_f32`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，477 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L477-L479)

<a id="binding-135720bbd5e7060d"></a> `Reduction_TensorReduce / nhwc_ANY_w_s32`。计算元素采用 `int`；输出元素采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，425 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L425-L427)

<a id="binding-d4622422d5446c3c"></a> `Reduction_TensorReduce / nhwc_OR_w_u32`。计算元素采用 `int`；输出元素采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，399 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L399-L401)

<a id="binding-23ab426709e19d6e"></a> `Reduction_TensorReduce / nhwc_XOR_w_u32`。计算元素采用 `int`；输出元素采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，347 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L347-L349)

<a id="binding-2fe5389a385ff2a9"></a> `Reduction_TensorReduce / nhwc_maximum_w_cf32`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，297 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L297-L299)

<a id="binding-168fab87505e1469"></a> `Reduction_TensorReduce / nhwc_minimum_w_cf32`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，321 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L321-L323)

<a id="binding-12f5e0860903f6cc"></a> `Reduction_TensorReduce / nhwc_reduce_w_cf32`。计算元素采用 `complex<float>`；输出元素采用 `complex<float>`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，271 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L271-L273)

<a id="binding-1942431905ed6fea"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x1_f16x1`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，225 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L225-L227)

<a id="binding-bc03e7a3654095fb"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x2_f16x2`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，201 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L201-L203)

<a id="binding-b78a12418cff21d7"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x8_f16x8`。计算元素采用 `float`；输出元素采用 `float`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，177 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L177-L179)

<a id="binding-528ab22d650e096d"></a> `Reduction_TensorReduce / nhwc_reduce_w_s32x4`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_reduce_strided.cu，249 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L249)

<a id="binding-e43e1c065805da2d"></a> `ReduceSplitKTestbed`。累加元素采用 `typename ReductionKernel::ElementAccumulator`；输出元素采用 `typename ReductionKernel::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [reduce_splitk.cu，71 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L71-L73)

<a id="binding-7a2bda837dc0f1f6"></a> `Reduction_ReduceSplitK / f32_f32_f16_2_4x64`。累加元素采用 `float`；输出元素采用 `half_t`；形状采用 `MatrixShape<4, 64>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [reduce_splitk.cu，322 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L322-L325)

<a id="binding-d8c2d9849a5d8a6b"></a> `Reduction_ReduceSplitK / f32_f32_f16_8_4x64`。累加元素采用 `float`；输出元素采用 `half_t`；形状采用 `MatrixShape<4, 64>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [reduce_splitk.cu，358 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L358-L361)

<a id="binding-8bc0c21561ac42e3"></a> `Reduction_ReduceSplitK / f32_f32_f32_1_1x32`。累加元素采用 `float`；输出元素采用 `float`；形状采用 `MatrixShape<1, 32>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [reduce_splitk.cu，250 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L250-L253)

<a id="binding-8d7a365530d377de"></a> `Reduction_ReduceSplitK / f32_f32_f32_2_4x64`。累加元素采用 `float`；输出元素采用 `float`；形状采用 `MatrixShape<4, 64>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [reduce_splitk.cu，286 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L286-L289)

[返回PORTABLE reduce 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-1a18788cd)
