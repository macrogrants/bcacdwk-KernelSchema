# SM80 gemm · 操作数、布局与 tile 的绑定（2）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-9803949bfd056584"></a> `DefaultMultistageMmaComplexCore`。下列对应各自行号的局部作用域。A 元素采用 `complex<RealA>`（源 1165 行）；A 元素采用 `complex<double>`（源 114 行）；A 元素采用 `complex<float>`（源 640 行）；B 元素采用 `complex<RealB>`（源 1167 行）；B 元素采用 `complex<double>`（源 116 行）；B 元素采用 `complex<float>`（源 642 行）；C 元素采用 `complex<RealC>`（源 1169 行）；C 元素采用 `complex<double>`（源 118 行）；C 元素采用 `complex<float>`（源 644 行）；单条指令形状采用 1×1×1（源 1164 行）；单条指令形状采用 16×8×8（源 639 行）；A 的存储布局采用 列主序（源 115 行）；A 的存储布局采用 行主序（源 377 行）；B 的存储布局采用 列主序（源 248 行）；B 的存储布局采用 行主序（源 117 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [default_multistage_mma_complex_core_sm80.h，114 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L114-L1679)

<a id="binding-7ae963f5df79117c"></a> `::add_pointer_offset`。下列对应各自行号的局部作用域。元素类型采用 `complex<float>`（源 2206 行）；元素类型采用 `complex<float>`（源 1897 行）；张量坐标类型采用 `typename TensorRef::TensorCoord`（源 134 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_complex_tensor_op_tile_iterator_sm80.h，134 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L134-L2236)

<a id="binding-506d7562192a3260"></a> `MmaTensorOpAccumulatorTileIterator< Shape_, complex<RealElement>, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`。元素类型采用 `complex<RealElement>`；张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_complex_tensor_op_tile_iterator_sm80.h，826 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L826-L853)

<a id="binding-a85b422b262f0fc7"></a> `MmaTensorOpMultiplicandTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_complex_tensor_op_tile_iterator_sm80.h，411 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L411-L1691)

<a id="binding-7112ec87b16141c7"></a> `MmaTensorOpGaussianComplexAccumulatorTileIterator`。元素类型采用 `complex<RealElement>`；张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_gaussian_complex_tensor_op_tile_iterator_sm80.h，104 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L104-L128)

<a id="binding-30ee2f717704b0c0"></a> `::add_pointer_offset`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_sm80.h，134 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L134-L889)

<a id="binding-bf76fa0b8dc38bf9"></a> `MmaTensorOpMultiplicandTileIterator`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_sm80.h，427 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L427-L2263)

<a id="binding-43c8abb728c1ea54"></a> `MmaTensorOpMultiplicandTileIteratorCanonical::else`。张量坐标类型采用 `typename TensorRef::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [mma_tensor_op_tile_iterator_sm80.h，1666 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1666)

<a id="binding-5a50e9857ee3b4d6"></a> `ColumnMajorTensorOpMultiplicand64bCrosswise`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，444 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L444)

<a id="binding-b3e09a716afb4bb1"></a> `ColumnMajorTensorOpMultiplicandCongruous128b`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，711 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L711)

<a id="binding-132500633c97d8ba"></a> `ColumnMajorTensorOpMultiplicandCongruous64b`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，166 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L166)

<a id="binding-9f41ee794f3d4d44"></a> `ColumnMajorTensorOpMultiplicandCrosswise128x4`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，987 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L987)

<a id="binding-774d91b187a9a140"></a> `RowMajorTensorOpMultiplicand64bCrosswise`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，527 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L527)

<a id="binding-16047ab70461ce10"></a> `RowMajorTensorOpMultiplicandCongruous128b`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，801 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L801)

<a id="binding-a223602783791663"></a> `RowMajorTensorOpMultiplicandCongruous64b`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，256 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L256)

<a id="binding-884d7f860accf270"></a> `RowMajorTensorOpMultiplicandCrosswise128x4`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，1070 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L1070)

<a id="binding-747bc48543ecf39a"></a> `TensorOpMultiplicand64bCrosswise`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，345 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L345)

<a id="binding-e7bec53fb369a96e"></a> `TensorOpMultiplicandCongruous128b`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，609 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L609)

<a id="binding-5d376ac80fc4ecfa"></a> `TensorOpMultiplicandCongruous64b`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，64 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L64)

<a id="binding-d8bd794c9ee9c52f"></a> `TensorOpMultiplicandCrosswise128x4`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，890 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L890)

<a id="binding-0c772bc144b9afb3"></a> `RegularTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，261 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L261-L1462)

<a id="binding-b29ff43a957e1355"></a> `RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicand64bCrosswise, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，450 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L450)

<a id="binding-30c8d2a63f70f1cb"></a> `RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous128b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，825 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L825)

<a id="binding-29f8592902c1e46d"></a> `RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous64b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，86 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L86)

<a id="binding-0a94867c10702931"></a> `RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCrosswise128x4, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，1190 行起](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1190)

<a id="binding-a2c1971d7e55acfc"></a> `::run_fused_conv2d_fprop_optimized_f16_sm80_rf_res`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm80_rf.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L147-L163)

<a id="binding-235deb22f9e9d6ec"></a> `::run_nonfused_conv2d_fprop_optimized_f16_sm80`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm80_rf.cu，65 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_rf.cu#L65-L80)

<a id="binding-a99bc3f98f294e05"></a> `::run_fused_conv2d_fprop_optimized_f16_sm80_shmem`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm80_shmem.cu，148 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L148-L164)

<a id="binding-c56413b85f57b176"></a> `::run_nonfused_conv2d_fprop_optimized_f16_sm80`。A 元素采用 `half_t`；累加元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；计算元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_f16_sm80_shmem.cu，65 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_f16_sm80_shmem.cu#L65-L80)

<a id="binding-446a2f47f1b7bc87"></a> `::run_fused_conv2d_fprop_optimized_s8_sm80_rf_res`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm80_rf.cu，148 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L148-L164)

<a id="binding-612745df84f63499"></a> `::run_nonfused_conv2d_fprop_optimized_s8_sm80`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm80_rf.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_rf.cu#L64-L79)

<a id="binding-48a365e108e2b39d"></a> `::run_fused_conv2d_fprop_optimized_s8_sm80_shmem`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm80_shmem.cu，147 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L147-L163)

<a id="binding-050fefa440ea1bd5"></a> `::run_nonfused_conv2d_fprop_optimized_s8_sm80`。A 元素采用 `int8_t`；累加元素采用 `int32_t`；B 元素采用 `int8_t`；C 元素采用 `int8_t`；计算元素采用 `float`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_convs_s8_sm80_shmem.cu，64 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_convs_s8_sm80_shmem.cu#L64-L79)

<a id="binding-2fdc46398b992f18"></a> `::run_fused_gemm_f16_sm80_rf_res`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm80_rf.cu，130 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L130-L144)

<a id="binding-e492eb89ad6ec56f"></a> `::run_fused_gemm_f16_sm80_rf_res`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm80_rf.cu，130 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L130-L144)

<a id="binding-3fefb9d12234ae8c"></a> `::run_nonfused_gemm_f16_sm80`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm80_rf.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L54-L67)

<a id="binding-af2432e375c54280"></a> `::run_nonfused_gemm_f16_sm80`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm80_rf.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_rf.cu#L54-L67)

<a id="binding-9774f19a34db6434"></a> `::run_fused_gemm_f16_sm80_shmem`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm80_shmem.cu，130 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L130-L144)

<a id="binding-a9244f11507c6b66"></a> `::run_fused_gemm_f16_sm80_shmem`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm80_shmem.cu，130 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L130-L144)

<a id="binding-191265cfecdb32b7"></a> `::run_nonfused_gemm_f16_sm80`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm80_shmem.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L54-L67)

<a id="binding-8e8e80b5752f7e9e"></a> `::run_nonfused_gemm_f16_sm80`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_f16_sm80_shmem.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_f16_sm80_shmem.cu#L54-L67)

<a id="binding-2cd6ebe887f3ba0a"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_grouped_f16_sm80_rf.cu，189 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L189-L199)

<a id="binding-6edd593b1c479e09"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_grouped_f16_sm80_rf.cu，189 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L189-L199)

<a id="binding-046896cf8186a2ee"></a> `::run_fused_grouped_gemm_f16_sm80_rf_res`。累加元素采用 `half_t`；计算元素采用 `half_t`；输出元素采用 `half_t`；单条指令形状采用 16×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_grouped_f16_sm80_rf.cu，189 行起](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/13_two_tensor_op_fusion/fused_two_gemms_grouped_f16_sm80_rf.cu#L189-L199)

<a id="binding-98e7bb717d890514"></a> `::run_fused_gemm_s8_sm80_rf_res`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_rf.cu，139 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L139-L153)

<a id="binding-bc2221a6c1aec62c"></a> `::run_fused_gemm_s8_sm80_rf_res`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_rf.cu，139 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L139-L153)

<a id="binding-dc26c8fe0e4ff9e4"></a> `::run_fused_gemm_s8_sm80_rf_res_batch`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_rf.cu，226 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L226-L241)

<a id="binding-bd8d4d494c5823ff"></a> `::run_fused_gemm_s8_sm80_rf_res_batch`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_rf.cu，226 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L226-L241)

<a id="binding-c2f470474224f9d1"></a> `::run_nonfused_gemm_s8_sm80`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_rf.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L54-L67)

<a id="binding-85a2200c26cfa0bd"></a> `::run_nonfused_gemm_s8_sm80`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_rf.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_rf.cu#L54-L67)

<a id="binding-6f89e0858a50ee0b"></a> `::run_fused_gemm_s8_sm80_shmem`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_shmem.cu，138 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L138-L152)

<a id="binding-49ae6ff32930d831"></a> `::run_fused_gemm_s8_sm80_shmem`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_shmem.cu，138 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L138-L152)

<a id="binding-e8faa481a1ff29f8"></a> `::run_nonfused_gemm_s8_sm80`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_shmem.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L54-L67)

<a id="binding-088b0ee6487414d7"></a> `::run_nonfused_gemm_s8_sm80`。累加元素采用 `int32_t`；计算元素采用 `float`；输出元素采用 `int8_t`；单条指令形状采用 16×8×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [fused_two_gemms_s8_sm80_shmem.cu，54 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/fused_two_gemms_s8_sm80_shmem.cu#L54-L67)

<a id="binding-f186482e4233968c"></a> `SM80_CP_ASYNC_CACHEALWAYS`。D 结果的寄存器接口采用 1 个 `TD`；源端寄存器采用 1 个 `TS`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm80.hpp，49 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L49-L50)

<a id="binding-8695a6d061491df9"></a> `SM80_CP_ASYNC_CACHEALWAYS_ZFILL`。D 结果的寄存器接口采用 1 个 `TD`；源端寄存器采用 1 个 `TS`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm80.hpp，103 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L103-L104)

<a id="binding-1030cac78d7e5196"></a> `SM80_CP_ASYNC_CACHEGLOBAL`。D 结果的寄存器接口采用 1 个 `TD`；源端寄存器采用 1 个 `TS`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm80.hpp，76 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L76-L77)

<a id="binding-4f3950a84d68c464"></a> `SM80_CP_ASYNC_CACHEGLOBAL_ZFILL`。D 结果的寄存器接口采用 1 个 `TD`；源端寄存器采用 1 个 `TS`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [copy_sm80.hpp，133 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm80.hpp#L133-L134)

<a id="binding-cf3faefa180e4011"></a> `SM80_16x8x128_S32U1U1S32_TN_ANDPOPC`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，2079 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L2079-L2082)

<a id="binding-db0936c497fa81f2"></a> `SM80_16x8x128_S32U1U1S32_TN_XORPOPC`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，2178 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L2178-L2181)

<a id="binding-ca135dc4c1c6e461"></a> `SM80_16x8x16_F16F16F16F16_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 2 个 `uint32_t`；D 结果的寄存器接口采用 2 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，94 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L94-L97)

<a id="binding-2294c5569295342e"></a> `SM80_16x8x16_F32BF16BF16F32_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `float`；D 结果的寄存器接口采用 4 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，226 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L226-L229)

<a id="binding-e3cc3430993ee28d"></a> `SM80_16x8x16_F32F16F16F32_TN`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `float`；D 结果的寄存器接口采用 4 个 `float`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，160 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L160-L163)

<a id="binding-fab606022127ca15"></a> `SM80_16x8x16_S32S8S8S32_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，528 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L528-L531)

<a id="binding-b14f27859bc4302e"></a> `SM80_16x8x16_S32S8S8S32_TN_SATURATE`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，561 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L561-L564)

<a id="binding-3cdfc611d047aff1"></a> `SM80_16x8x16_S32S8U8S32_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，726 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L726-L729)

<a id="binding-91b79f70820e52a1"></a> `SM80_16x8x16_S32S8U8S32_TN_SATURATE`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，759 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L759-L762)

<a id="binding-1cb5d530eeac5608"></a> `SM80_16x8x16_S32U8S8S32_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，924 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L924-L927)

<a id="binding-e4c7532240b80245"></a> `SM80_16x8x16_S32U8S8S32_TN_SATURATE`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，957 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L957-L960)

<a id="binding-10b621bdad4ed6c8"></a> `SM80_16x8x16_S32U8U8S32_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，1122 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L1122-L1125)

<a id="binding-b5989f0befdbf4a7"></a> `SM80_16x8x16_S32U8U8S32_TN_SATURATE`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，1155 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L1155-L1158)

<a id="binding-65abd5133c5838b2"></a> `SM80_16x8x256_S32U1U1S32_TN_ANDPOPC`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，2112 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L2112-L2115)

<a id="binding-e524aa5e2762c833"></a> `SM80_16x8x256_S32U1U1S32_TN_XORPOPC`。A 输入的寄存器接口采用 4 个 `uint32_t`；B 输入的寄存器接口采用 2 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，2211 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L2211-L2214)

<a id="binding-558ea44aaa3cd286"></a> `SM80_16x8x32_S32S4S4S32_TN`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，1320 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L1320-L1323)

<a id="binding-07a2090d43c29a57"></a> `SM80_16x8x32_S32S4S4S32_TN_SATURATE`。A 输入的寄存器接口采用 2 个 `uint32_t`；B 输入的寄存器接口采用 1 个 `uint32_t`；C 累加输入的寄存器接口采用 4 个 `uint32_t`；D 结果的寄存器接口采用 4 个 `uint32_t`。这些类型描述调用接口分量。一个 64 位描述符可指向共享内存；这里的数组长度不等于编译器最终分配的 registers/thread。 [mma_sm80.hpp，1353 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm80.hpp#L1353-L1356)

[返回SM80 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-dee710a99)
