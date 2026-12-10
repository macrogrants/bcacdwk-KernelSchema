# PORTABLE epilogue · 操作数、布局与 tile 的绑定（9）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-5b9bcbf7c33ce7ef"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_128x64_64x32x8`。元素类型采用 `half_t`；累加元素采用 `float`；C 元素采用 `ElementAccumulator`；计算元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×8；A 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；B 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；C 的存储布局采用 行主序；形状采用 128×64×8；warp tile采用 64×32×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_with_reduction_tensor_op.cu，340 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L340-L355)

<a id="binding-26ba65a8e77faf2e"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_256x128_64x64x8`。元素类型采用 `half_t`；累加元素采用 `float`；C 元素采用 `ElementAccumulator`；计算元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×8；A 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；B 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；C 的存储布局采用 行主序；形状采用 256×128×8；warp tile采用 64×64×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_with_reduction_tensor_op.cu，751 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L751-L766)

<a id="binding-7acc7314b8b2949c"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_256x128_64x64x8`。元素类型采用 `half_t`；累加元素采用 `float`；C 元素采用 `ElementAccumulator`；计算元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×8；A 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；B 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；C 的存储布局采用 行主序；形状采用 256×128×8；warp tile采用 64×64×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_with_reduction_tensor_op.cu，751 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L751-L766)

<a id="binding-7af5633a7647b06c"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_64x128_32x64x8`。元素类型采用 `half_t`；累加元素采用 `float`；C 元素采用 `ElementAccumulator`；计算元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×8；A 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；B 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；C 的存储布局采用 行主序；形状采用 64×128×8；warp tile采用 32×64×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_with_reduction_tensor_op.cu，479 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L479-L494)

<a id="binding-58380e3f1071fed8"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_64x128_32x64x8`。元素类型采用 `half_t`；累加元素采用 `float`；C 元素采用 `ElementAccumulator`；计算元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×8；A 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；B 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；C 的存储布局采用 行主序；形状采用 64×128×8；warp tile采用 32×64×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_with_reduction_tensor_op.cu，479 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L479-L494)

<a id="binding-d93fed8a98835c06"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_64x64_64x64x8`。元素类型采用 `half_t`；累加元素采用 `float`；C 元素采用 `ElementAccumulator`；计算元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×8；A 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；B 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；C 的存储布局采用 行主序；形状采用 64×64×8；warp tile采用 64×64×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_with_reduction_tensor_op.cu，136 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L136-L151)

<a id="binding-64d6bf4c39a1eb57"></a> `SM75_Epilogue_with_reduction_threadblock / f32_tensor_op_64x64_64x64x8`。元素类型采用 `half_t`；累加元素采用 `float`；C 元素采用 `ElementAccumulator`；计算元素采用 `float`；输出元素采用 `float`；单条指令形状采用 16×8×8；A 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；B 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`；C 的存储布局采用 行主序；形状采用 64×64×8；warp tile采用 64×64×8。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [epilogue_with_reduction_tensor_op.cu，136 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L136-L151)

<a id="binding-5ea76d0a6245eb17"></a> `EpilogueWithReductionTestbed`。累加元素采用 `typename Epilogue::ElementAccumulator`；计算元素采用 `typename Epilogue::OutputOp::ElementCompute`；输出元素采用 `typename Epilogue::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_reduction_testbed.h，170 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L170-L173)

<a id="binding-3b31a0c5d6edb15a"></a> `EpilogueWithReductionTestbed`。累加元素采用 `typename Epilogue::ElementAccumulator`；计算元素采用 `typename Epilogue::OutputOp::ElementCompute`；输出元素采用 `typename Epilogue::ElementOutput`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [epilogue_with_reduction_testbed.h，170 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L170-L173)

<a id="binding-93aaa661ccaaacd9"></a> `ThreadMap / f16_tensor_op_128x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，305 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L305)

<a id="binding-bcea5cf4049eb1a2"></a> `ThreadMap / f16_tensor_op_128x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，305 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L305)

<a id="binding-e0a79c688621aacb"></a> `ThreadMap / f16_tensor_op_128x256_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<256, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，327 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L327)

<a id="binding-e2ad0b52ca7b628b"></a> `ThreadMap / f16_tensor_op_128x256_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<256, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，327 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L327)

<a id="binding-5a97bafc98620eda"></a> `ThreadMap / f16_tensor_op_128x64_64x32x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，338 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L338)

<a id="binding-a462b556322260f7"></a> `ThreadMap / f16_tensor_op_128x64_64x32x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，338 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L338)

<a id="binding-3c3311aeb45ab69b"></a> `ThreadMap / f16_tensor_op_256x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，316 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L316)

<a id="binding-1e68cc13200a3efd"></a> `ThreadMap / f16_tensor_op_256x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，316 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L316)

<a id="binding-187cd7fabcc46123"></a> `ThreadMap / f16_tensor_op_64x128_128x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 1, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，349 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L349)

<a id="binding-f3003c639eea5c11"></a> `ThreadMap / f16_tensor_op_64x128_128x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 1, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，349 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L349)

<a id="binding-ff92d71d5ecc3100"></a> `ThreadMap / f16_tensor_op_64x64_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 8, 1, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，293 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L293)

<a id="binding-a2dde1db20be6ed7"></a> `ThreadMap / f16_tensor_op_64x64_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 8, 1, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，293 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L293)

<a id="binding-7fa0f57886975552"></a> `ThreadMap / f32_tensor_op_128x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，371 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L371)

<a id="binding-451f75e65e8876cf"></a> `ThreadMap / f32_tensor_op_128x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，371 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L371)

<a id="binding-9198b95c479ce344"></a> `ThreadMap / f32_tensor_op_128x256_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<256, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，393 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L393)

<a id="binding-fb932a23c089ce8b"></a> `ThreadMap / f32_tensor_op_128x256_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<256, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，393 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L393)

<a id="binding-4e2aa425c3744a88"></a> `ThreadMap / f32_tensor_op_128x64_64x32x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，404 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L404)

<a id="binding-c30a49256c365f49"></a> `ThreadMap / f32_tensor_op_128x64_64x32x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 8, 2, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，404 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L404)

<a id="binding-e0cde38842f38020"></a> `ThreadMap / f32_tensor_op_256x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，382 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L382)

<a id="binding-14f532befdf60c44"></a> `ThreadMap / f32_tensor_op_256x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，382 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L382)

<a id="binding-ee2b1b078542219b"></a> `ThreadMap / f32_tensor_op_64x128_128x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 1, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，415 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L415)

<a id="binding-528b28b304c36365"></a> `ThreadMap / f32_tensor_op_64x128_128x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 8, 1, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，415 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L415)

<a id="binding-06a69f97e78b73bc"></a> `ThreadMap / f32_tensor_op_64x64_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 8, 1, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，360 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L360)

<a id="binding-52fc1b93492e3b93"></a> `ThreadMap / f32_tensor_op_64x64_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 8, 1, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，360 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L360)

<a id="binding-fdcea52aedc1034f"></a> `ThreadMap / f32_volta_tensor_op_128x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 2, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，472 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L472)

<a id="binding-5ee998e204997e50"></a> `ThreadMap / f32_volta_tensor_op_128x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 2, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，472 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L472)

<a id="binding-217769cb85836121"></a> `ThreadMap / f32_volta_tensor_op_128x256_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<256, 2, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，483 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L483)

<a id="binding-9baaf8173cd94e77"></a> `ThreadMap / f32_volta_tensor_op_128x256_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<256, 2, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，483 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L483)

<a id="binding-915a66551d23fb05"></a> `ThreadMap / f32_volta_tensor_op_128x64_64x32x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 2, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，461 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L461)

<a id="binding-4177e2b419b11909"></a> `ThreadMap / f32_volta_tensor_op_128x64_64x32x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 2, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，461 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L461)

<a id="binding-73dfa6f0a66cfdb9"></a> `ThreadMap / f32_volta_tensor_op_128x64_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 2, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，450 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L450)

<a id="binding-6e02d04004fd3394"></a> `ThreadMap / f32_volta_tensor_op_128x64_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 2, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，450 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L450)

<a id="binding-2d32c0025674c670"></a> `ThreadMap / f32_volta_tensor_op_256x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 2, 4, 4, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，494 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L494)

<a id="binding-ed2becdb531452fb"></a> `ThreadMap / f32_volta_tensor_op_256x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 2, 4, 4, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，494 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L494)

<a id="binding-8fa95ed5b6559b86"></a> `ThreadMap / f32_volta_tensor_op_64x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 2, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，439 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L439)

<a id="binding-94487f4bee887e3d"></a> `ThreadMap / f32_volta_tensor_op_64x128_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<128, 2, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，439 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L439)

<a id="binding-ce9128c6941664f3"></a> `ThreadMap / f32_volta_tensor_op_64x64_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 2, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，428 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L428)

<a id="binding-a4ba301cebe704b8"></a> `ThreadMap / f32_volta_tensor_op_64x64_64x64x8`。形状采用 `epilogue::threadblock::OutputTileShape<64, 2, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，428 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L428)

<a id="binding-ae98579de33a980d"></a> `ThreadMap / simt_128x128_32x64x1`。形状采用 `epilogue::threadblock::OutputTileShape<128, 1, 4, 4, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，540 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L540)

<a id="binding-dccde38407d38390"></a> `ThreadMap / simt_128x128_32x64x1`。形状采用 `epilogue::threadblock::OutputTileShape<128, 1, 4, 4, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，540 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L540)

<a id="binding-0f62cbe172a507ed"></a> `ThreadMap / simt_32x128_32x64x1`。形状采用 `epilogue::threadblock::OutputTileShape<128, 1, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，518 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L518)

<a id="binding-2d5b9852795ea69f"></a> `ThreadMap / simt_32x128_32x64x1`。形状采用 `epilogue::threadblock::OutputTileShape<128, 1, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，518 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L518)

<a id="binding-568a5ce51e17ce9c"></a> `ThreadMap / simt_32x64_32x64x1`。形状采用 `epilogue::threadblock::OutputTileShape<64, 1, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，507 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L507)

<a id="binding-5529e1f823a9655a"></a> `ThreadMap / simt_32x64_32x64x1`。形状采用 `epilogue::threadblock::OutputTileShape<64, 1, 4, 1, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，507 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L507)

<a id="binding-189e521ad11dc8b9"></a> `ThreadMap / simt_64x128_32x64x1`。形状采用 `epilogue::threadblock::OutputTileShape<128, 1, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，529 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L529)

<a id="binding-6ce9575323e49087"></a> `ThreadMap / simt_64x128_32x64x1`。形状采用 `epilogue::threadblock::OutputTileShape<128, 1, 4, 2, 1>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [output_tile_threadmap.cu，529 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L529)

<a id="binding-f1329c07d43018c8"></a> `PredicatedTileIterator / simt_128x128x8_32x64x1`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，1013 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1013)

<a id="binding-6825feb3cf9b0737"></a> `PredicatedTileIterator / simt_128x128x8_32x64x1`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 128, 1, 4, 4, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，1035 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1035)

<a id="binding-848c6b55c8326ea9"></a> `PredicatedTileIterator / simt_128x128x8_32x64x1`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，1013 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1013)

<a id="binding-29b4322ebe5bd25b"></a> `PredicatedTileIterator / simt_128x128x8_32x64x1`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 128, 1, 4, 4, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，1035 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1035)

<a id="binding-ef9f557716fccaf7"></a> `PredicatedTileIterator / simt_32x64x8_32x64x1`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，896 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L896)

<a id="binding-cdb49f7c18210cb1"></a> `PredicatedTileIterator / simt_32x64x8_32x64x1`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 64, 1, 4, 1, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，918 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L918)

<a id="binding-870a392e7ecce61d"></a> `PredicatedTileIterator / simt_32x64x8_32x64x1`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，896 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L896)

<a id="binding-d391af29042e264c"></a> `PredicatedTileIterator / simt_32x64x8_32x64x1`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 64, 1, 4, 1, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，918 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L918)

<a id="binding-f3a21207b70ef85f"></a> `PredicatedTileIterator / tensor_op_128x256x32_64x64x8`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，362 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L362)

<a id="binding-bf8cb39a43f8fe0f"></a> `PredicatedTileIterator / tensor_op_128x256x32_64x64x8`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 256, 8, 2, 1, 8 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，384 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L384)

<a id="binding-225b10157297da88"></a> `PredicatedTileIterator / tensor_op_128x256x32_64x64x8`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，362 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L362)

<a id="binding-5f75346a91b79208"></a> `PredicatedTileIterator / tensor_op_128x256x32_64x64x8`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 256, 8, 2, 1, 8 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，384 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L384)

<a id="binding-5dda62e13f49c4bc"></a> `PredicatedTileIterator / tensor_op_128x64x32_64x64x8`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，242 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L242)

<a id="binding-fa83277c39dc148b"></a> `PredicatedTileIterator / tensor_op_128x64x32_64x64x8`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 64, 8, 2, 1, 8 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，264 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L264)

<a id="binding-11e9dd1e5213faea"></a> `PredicatedTileIterator / tensor_op_128x64x32_64x64x8`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，242 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L242)

<a id="binding-aadbc8f13fbf42c3"></a> `PredicatedTileIterator / tensor_op_128x64x32_64x64x8`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 64, 8, 2, 1, 8 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，264 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L264)

<a id="binding-cab793eec51253ec"></a> `PredicatedTileIterator / tensor_op_64x64x32_64x64x8`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，119 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L119)

<a id="binding-69a3ba7e39e80eeb"></a> `PredicatedTileIterator / tensor_op_64x64x32_64x64x8`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 64, 8, 1, 1, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L147)

<a id="binding-eb7c5468836142d9"></a> `PredicatedTileIterator / tensor_op_64x64x32_64x64x8`。元素类型采用 `int`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [predicated_tile_iterator.cu，119 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L119)

<a id="binding-9bf15c7559629055"></a> `PredicatedTileIterator / tensor_op_64x64x32_64x64x8`。编译分支 1，前项的 else 分支。形状采用 `epilogue::threadblock::OutputTileShape< 64, 8, 1, 1, 1 >`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [predicated_tile_iterator.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L147)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1a18788cd)
