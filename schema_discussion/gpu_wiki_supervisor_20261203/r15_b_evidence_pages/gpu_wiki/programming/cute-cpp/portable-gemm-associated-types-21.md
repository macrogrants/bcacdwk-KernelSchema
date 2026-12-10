# PORTABLE gemm · 构建器与关联类型（21）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-8259787960efa2"></a> **`PitchLinearWarpRakedThreadMap::Detail`**。

<a id="type-8259787960efa2-871e4f"></a> 单次访问类型 `ShapeInAccesses` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L255)

<a id="type-8259787960efa2-1d91d6"></a> 迭代计数配置 `WarpAccessIterations` 在此特化采用 `layout::PitchLinearShape< ShapeInAccesses::kContiguous / WarpThreadArrangement::kContiguous, ShapeInAccesses::kStrided / WarpThreadArrangement::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L269)

<a id="type-b0f4a6e831693b"></a> **`PitchLinearWarpRakedThreadMap::Detail`**。

<a id="type-b0f4a6e831693b-871e4f"></a> 单次访问类型 `ShapeInAccesses` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L255)

<a id="type-b0f4a6e831693b-1d91d6"></a> 迭代计数配置 `WarpAccessIterations` 在此特化采用 `layout::PitchLinearShape< ShapeInAccesses::kContiguous / WarpThreadArrangement::kContiguous, ShapeInAccesses::kStrided / WarpThreadArrangement::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L269)

<a id="type-4171a4835b5e75"></a> **`PitchLinearWarpRakedThreadMap::Detail`**。

<a id="type-4171a4835b5e75-871e4f"></a> 单次访问类型 `ShapeInAccesses` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L255)

<a id="type-4171a4835b5e75-1d91d6"></a> 迭代计数配置 `WarpAccessIterations` 在此特化采用 `layout::PitchLinearShape< ShapeInAccesses::kContiguous / WarpThreadArrangement::kContiguous, ShapeInAccesses::kStrided / WarpThreadArrangement::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L269)

<a id="type-cd01b6b1790ef1"></a> **`PitchLinearWarpStripedThreadMap`**。

<a id="type-cd01b6b1790ef1-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L664)

<a id="type-cd01b6b1790ef1-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L711)

<a id="type-6a85993ecb88d1"></a> **`PitchLinearWarpStripedThreadMap`**。

<a id="type-6a85993ecb88d1-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L664)

<a id="type-6a85993ecb88d1-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L711)

<a id="type-37809a7b87eaba"></a> **`PitchLinearWarpStripedThreadMap`**。

<a id="type-37809a7b87eaba-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L664)

<a id="type-37809a7b87eaba-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L711)

<a id="type-b58d35082c9855"></a> **`PitchLinearWarpStripedThreadMap::Detail`**。

<a id="type-b58d35082c9855-871e4f"></a> 单次访问类型 `ShapeInAccesses` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L683)

<a id="type-b58d35082c9855-1d91d6"></a> 迭代计数配置 `WarpAccessIterations` 在此特化采用 `layout::PitchLinearShape< ShapeInAccesses::kContiguous / WarpThreadArrangement::kContiguous, ShapeInAccesses::kStrided / WarpThreadArrangement::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L689)

<a id="type-b587fe7ee5bedc"></a> **`PitchLinearWarpStripedThreadMap::Detail`**。

<a id="type-b587fe7ee5bedc-871e4f"></a> 单次访问类型 `ShapeInAccesses` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L683)

<a id="type-b587fe7ee5bedc-1d91d6"></a> 迭代计数配置 `WarpAccessIterations` 在此特化采用 `layout::PitchLinearShape< ShapeInAccesses::kContiguous / WarpThreadArrangement::kContiguous, ShapeInAccesses::kStrided / WarpThreadArrangement::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L689)

<a id="type-50762bd119afd7"></a> **`PitchLinearWarpStripedThreadMap::Detail`**。

<a id="type-50762bd119afd7-871e4f"></a> 单次访问类型 `ShapeInAccesses` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L683)

<a id="type-50762bd119afd7-1d91d6"></a> 迭代计数配置 `WarpAccessIterations` 在此特化采用 `layout::PitchLinearShape< ShapeInAccesses::kContiguous / WarpThreadArrangement::kContiguous, ShapeInAccesses::kStrided / WarpThreadArrangement::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L689)

<a id="type-e7e1fc1fc8d1d4"></a> **`PlanarComplexReference`**。

<a id="type-e7e1fc1fc8d1d4-6904f9"></a> 元素或操作数表示 `ComplexElement` 在此特化采用 `complex<Element>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/tensor_ref_planar_complex.h#L55)

<a id="type-b68cadd9e22f2c"></a> **`PlanarComplexReference`**。

<a id="type-b68cadd9e22f2c-6904f9"></a> 元素或操作数表示 `ComplexElement` 在此特化采用 `complex<Element>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_ref_planar_complex.h#L55)

<a id="type-3f228ecccc7073"></a> **`Policy`**。

<a id="type-3f228ecccc7073-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L156)

<a id="type-3f228ecccc7073-f7085b"></a> 迭代计数配置 `AccumulatorIterations` 在此特化采用 `MatrixShape<AccumulatorShape::kRow / InstructionShape::kM, AccumulatorShape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L159)

<a id="type-3f228ecccc7073-ce7a4d"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, AccumulatorShape::kCount / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L181)

<a id="type-3f228ecccc7073-1f4fff"></a> 元素或操作数表示 `ElementScaleBias` 随 `OutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L184)

<a id="type-3f228ecccc7073-4968ed"></a> 每线程片段类型 `ScaleBiasFragment` 在此特化采用 `Array<ElementScaleBias, InstructionShape::kM * InstructionShape::kK / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L187)

<a id="type-3f228ecccc7073-db9547"></a> 单次访问类型 `ScaleBiasAccessType` 在此特化采用 `Array<ElementScaleBias, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L196)

<a id="type-3f228ecccc7073-5721eb"></a> 迭代计数配置 `AccessIterations` 在此特化采用 `MatrixShape<MmaIterations::kRow * kIterationsPerInstruction, MmaIterations::kColumn / kIterationsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L391)

<a id="type-3f228ecccc7073-05b5f4"></a> 单次访问类型 `ScaleBiasAccessType` 在此特化采用 `Array<ElementScaleBias, kElementsPerIteration>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L425)

<a id="type-a795646840d6bf"></a> **`Policy`**。

<a id="type-a795646840d6bf-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L156)

<a id="type-a795646840d6bf-f7085b"></a> 迭代计数配置 `AccumulatorIterations` 在此特化采用 `MatrixShape<AccumulatorShape::kRow / InstructionShape::kM, AccumulatorShape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L159)

<a id="type-a795646840d6bf-ce7a4d"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, AccumulatorShape::kCount / kThreads>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L181)

<a id="type-a795646840d6bf-1f4fff"></a> 元素或操作数表示 `ElementScaleBias` 随 `OutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L184)

<a id="type-a795646840d6bf-4968ed"></a> 每线程片段类型 `ScaleBiasFragment` 在此特化采用 `Array<ElementScaleBias, InstructionShape::kM * InstructionShape::kK / kThreads>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L187)

<a id="type-a795646840d6bf-db9547"></a> 单次访问类型 `ScaleBiasAccessType` 在此特化采用 `Array<ElementScaleBias, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L196)

<a id="type-a795646840d6bf-5721eb"></a> 迭代计数配置 `AccessIterations` 在此特化采用 `MatrixShape<MmaIterations::kRow * kIterationsPerInstruction, MmaIterations::kColumn / kIterationsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L391)

<a id="type-a795646840d6bf-05b5f4"></a> 单次访问类型 `ScaleBiasAccessType` 在此特化采用 `Array<ElementScaleBias, kElementsPerIteration>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L425)

<a id="type-77063cb8f6452e"></a> **`Policy`**。

<a id="type-77063cb8f6452e-ac5c39"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / Layout::kElementsPerAccess / LdsmShapeContiguous, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L179)

<a id="type-77063cb8f6452e-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3328)

<a id="type-0fb063c9ae2d13"></a> **`Policy`**。

<a id="type-0fb063c9ae2d13-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L156)

<a id="type-0fb063c9ae2d13-f7085b"></a> 迭代计数配置 `AccumulatorIterations` 在此特化采用 `MatrixShape<AccumulatorShape::kRow / InstructionShape::kM, AccumulatorShape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L159)

<a id="type-0fb063c9ae2d13-ce7a4d"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, AccumulatorShape::kCount / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L181)

<a id="type-0fb063c9ae2d13-1f4fff"></a> 元素或操作数表示 `ElementScaleBias` 随 `OutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L184)

<a id="type-0fb063c9ae2d13-4968ed"></a> 每线程片段类型 `ScaleBiasFragment` 在此特化采用 `Array<ElementScaleBias, InstructionShape::kM * InstructionShape::kK / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L187)

<a id="type-0fb063c9ae2d13-db9547"></a> 单次访问类型 `ScaleBiasAccessType` 在此特化采用 `Array<ElementScaleBias, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L196)

<a id="type-0fb063c9ae2d13-5721eb"></a> 迭代计数配置 `AccessIterations` 在此特化采用 `MatrixShape<MmaIterations::kRow * kIterationsPerInstruction, MmaIterations::kColumn / kIterationsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L391)

<a id="type-0fb063c9ae2d13-05b5f4"></a> 单次访问类型 `ScaleBiasAccessType` 在此特化采用 `Array<ElementScaleBias, kElementsPerIteration>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L425)

<a id="type-b72482c3ba6915"></a> **`Policy`**。

<a id="type-b72482c3ba6915-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L135)

<a id="type-b72482c3ba6915-f7085b"></a> 迭代计数配置 `AccumulatorIterations` 在此特化采用 `MatrixShape<AccumulatorShape::kRow / InstructionShape::kM, AccumulatorShape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L138)

<a id="type-b72482c3ba6915-7cec92"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<Element, AccumulatorShape::kCount / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L160)

<a id="type-b72482c3ba6915-ce7a4d"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, AccumulatorShape::kCount / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L338)

<a id="type-8b4232bc97d70b"></a> **`Policy`**。

<a id="type-8b4232bc97d70b-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L156)

<a id="type-8b4232bc97d70b-f7085b"></a> 迭代计数配置 `AccumulatorIterations` 在此特化采用 `MatrixShape<AccumulatorShape::kRow / InstructionShape::kM, AccumulatorShape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L159)

<a id="type-8b4232bc97d70b-ce7a4d"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, AccumulatorShape::kCount / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L181)

<a id="type-8b4232bc97d70b-1f4fff"></a> 元素或操作数表示 `ElementScaleBias` 随 `OutputOp` 的关联类型 `ElementCompute` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L184)

<a id="type-8b4232bc97d70b-4968ed"></a> 每线程片段类型 `ScaleBiasFragment` 在此特化采用 `Array<ElementScaleBias, InstructionShape::kM * InstructionShape::kK / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L187)

<a id="type-8b4232bc97d70b-db9547"></a> 单次访问类型 `ScaleBiasAccessType` 在此特化采用 `Array<ElementScaleBias, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L196)

<a id="type-8b4232bc97d70b-5721eb"></a> 迭代计数配置 `AccessIterations` 在此特化采用 `MatrixShape<MmaIterations::kRow * kIterationsPerInstruction, MmaIterations::kColumn / kIterationsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L391)

<a id="type-8b4232bc97d70b-05b5f4"></a> 单次访问类型 `ScaleBiasAccessType` 在此特化采用 `Array<ElementScaleBias, kElementsPerIteration>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L425)

<a id="type-c0c59b36bad0b7"></a> **`Policy`**。

<a id="type-c0c59b36bad0b7-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L135)

<a id="type-c0c59b36bad0b7-f7085b"></a> 迭代计数配置 `AccumulatorIterations` 在此特化采用 `MatrixShape<AccumulatorShape::kRow / InstructionShape::kM, AccumulatorShape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L138)

<a id="type-c0c59b36bad0b7-7cec92"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<Element, AccumulatorShape::kCount / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L160)

<a id="type-c0c59b36bad0b7-ce7a4d"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, AccumulatorShape::kCount / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L338)

<a id="type-0741407f8a01e0"></a> **`Policy`**。

<a id="type-0741407f8a01e0-ac5c39"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / Layout::kElementsPerAccess / LdsmShapeContiguous, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L179)

<a id="type-0741407f8a01e0-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4157)

<a id="type-8a9ca39f4a5f71"></a> **`Policy`**。

<a id="type-8a9ca39f4a5f71-ac5c39"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / Layout::kElementsPerAccess / LdsmShapeContiguous, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L179)

<a id="type-8a9ca39f4a5f71-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4157)

<a id="type-1b8b3ce8011e06"></a> **`Policy::add_pointer_offset`**。

<a id="type-1b8b3ce8011e06-67ae05"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape<1, Shape::kStrided / kLdsmOpInner / LdsmShape::kStrided>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1412)

<a id="type-1b8b3ce8011e06-c1d711"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / kStridedPerSTG, Shape::kColumn / InterleavedN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3623)

<a id="type-d0564c2819306c"></a> **`Policy::add_pointer_offset`**。

<a id="type-d0564c2819306c-ac5c39"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / Layout::kElementsPerAccess / LdsmShapeContiguous, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L945)

<a id="type-d0564c2819306c-67ae05"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape<1, Shape::kStrided / kLdsmOpInner / LdsmShape::kStrided>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2232)

<a id="type-d0564c2819306c-c1d711"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / kStridedPerSTG, Shape::kColumn / InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4452)

<a id="type-4e6c4b660c9821"></a> **`Policy::add_pointer_offset`**。

<a id="type-4e6c4b660c9821-ac5c39"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / Layout::kElementsPerAccess / LdsmShapeContiguous, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L945)

<a id="type-4e6c4b660c9821-67ae05"></a> 迭代计数配置 `LdsmIterations` 在此特化采用 `layout::PitchLinearShape<1, Shape::kStrided / kLdsmOpInner / LdsmShape::kStrided>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2232)

<a id="type-4e6c4b660c9821-c1d711"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / kStridedPerSTG, Shape::kColumn / InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4452)

<a id="type-e1581d7cbc88e1"></a> **`Policy::operator--`**。

<a id="type-e1581d7cbc88e1-165fd7"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / LdsShapeContiguous / kLdsOpOuter, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L584)

<a id="type-50db636a203a91"></a> **`Policy::operator--`**。

<a id="type-50db636a203a91-165fd7"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / LdsShapeContiguous / kLdsOpOuter, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L584)

<a id="type-9bf66fba29f3f6"></a> **`Policy::operator--`**。

<a id="type-9bf66fba29f3f6-165fd7"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / LdsShapeContiguous / kLdsOpOuter, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L584)

<a id="type-82b991336218c4"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`**。

<a id="type-82b991336218c4-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L84)

<a id="type-82b991336218c4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L89)

<a id="type-fbdc6b60e3a128"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`**。

<a id="type-fbdc6b60e3a128-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L82)

<a id="type-fbdc6b60e3a128-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L87)

<a id="type-e0732d12e13823"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`**。

<a id="type-e0732d12e13823-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L84)

<a id="type-e0732d12e13823-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L89)

<a id="type-8b3c81621c7fa0"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`**。

<a id="type-8b3c81621c7fa0-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L82)

<a id="type-8b3c81621c7fa0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L87)

<a id="type-3f59622caf3b3f"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`**。

<a id="type-3f59622caf3b3f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L258)

<a id="type-3f59622caf3b3f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L263)

<a id="type-7502b4637a83e8"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`**。

<a id="type-7502b4637a83e8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L313)

<a id="type-7502b4637a83e8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L318)

<a id="type-cc6d14794a124d"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`**。

<a id="type-cc6d14794a124d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L258)

<a id="type-cc6d14794a124d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L263)

<a id="type-4140f162851c3f"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`**。

<a id="type-4140f162851c3f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L313)

<a id="type-4140f162851c3f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L318)

<a id="type-8c0add85ee9b80"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`**。

<a id="type-8c0add85ee9b80-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L81)

<a id="type-8c0add85ee9b80-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L86)

<a id="type-07ccb1a609698d"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`**。

<a id="type-07ccb1a609698d-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L83)

<a id="type-07ccb1a609698d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L88)

<a id="type-e5a2cef4ea06b3"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`**。

<a id="type-e5a2cef4ea06b3-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L83)

<a id="type-e5a2cef4ea06b3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L88)

<a id="type-ad04176e1f459b"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`**。

<a id="type-ad04176e1f459b-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L81)

<a id="type-ad04176e1f459b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L86)

<a id="type-2b9b21770fa0c6"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`**。

<a id="type-2b9b21770fa0c6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L257)

<a id="type-2b9b21770fa0c6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L262)

<a id="type-541a85311952b8"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`**。

<a id="type-541a85311952b8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L236)

<a id="type-541a85311952b8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L241)

<a id="type-84619038b23b67"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`**。

<a id="type-84619038b23b67-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L236)

<a id="type-84619038b23b67-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L241)

<a id="type-87f0f332fcb7e0"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`**。

<a id="type-87f0f332fcb7e0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L257)

<a id="type-87f0f332fcb7e0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L262)

<a id="type-8f1d37d249b315"></a> **`PredicatedTileAccessIterator`**。

<a id="type-8f1d37d249b315-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L697)

<a id="type-8f1d37d249b315-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L705)

<a id="type-8f1d37d249b315-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1384)

<a id="type-8f1d37d249b315-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1567)

<a id="type-8f1d37d249b315-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1754)

<a id="type-8f1d37d249b315-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1945)

<a id="type-d90239c184eabe"></a> **`PredicatedTileAccessIterator`**。

<a id="type-d90239c184eabe-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L697)

<a id="type-d90239c184eabe-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L705)

<a id="type-d90239c184eabe-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1384)

<a id="type-d90239c184eabe-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1567)

<a id="type-d90239c184eabe-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1754)

<a id="type-d90239c184eabe-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1945)

<a id="type-51d5762e8635f2"></a> **`PredicatedTileAccessIterator`**。

<a id="type-51d5762e8635f2-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L697)

<a id="type-51d5762e8635f2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L705)

<a id="type-51d5762e8635f2-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1384)

<a id="type-51d5762e8635f2-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1567)

<a id="type-51d5762e8635f2-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1754)

<a id="type-51d5762e8635f2-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1945)

<a id="type-2beb7b7c58d6db"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-2beb7b7c58d6db-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L489)

<a id="type-2beb7b7c58d6db-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L497)

<a id="type-938b3a8ff346f0"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-938b3a8ff346f0-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L489)

<a id="type-938b3a8ff346f0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L497)

<a id="type-78ace33ef48768"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator2dThreadTile`**。

<a id="type-78ace33ef48768-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L89)

<a id="type-78ace33ef48768-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L96)

<a id="type-78ace33ef48768-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L98)

<a id="type-be90996a571ff9"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator2dThreadTile`**。

<a id="type-be90996a571ff9-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L89)

<a id="type-be90996a571ff9-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L96)

<a id="type-be90996a571ff9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L98)

<a id="type-d5deb0b29e9b74"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-d5deb0b29e9b74-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L668)

<a id="type-d5deb0b29e9b74-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L676)

<a id="type-b3de9b99159b77"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-b3de9b99159b77-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L668)

<a id="type-b3de9b99159b77-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L676)

<a id="type-fceb013568c903"></a> **`PredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather, PermuteLayout>`**。

<a id="type-fceb013568c903-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L887)

<a id="type-fceb013568c903-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L895)

<a id="type-9e2b1e6c31ec91"></a> **`PredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather, PermuteLayout>`**。

<a id="type-9e2b1e6c31ec91-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L887)

<a id="type-9e2b1e6c31ec91-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L895)

<a id="type-8405dc2c69557f"></a> **`PredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather, PermuteLayout>`**。

<a id="type-8405dc2c69557f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L887)

<a id="type-8405dc2c69557f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L895)

<a id="type-b14062f680c6fe"></a> **`PredicatedTileAccessIteratorResidualLast`**。

<a id="type-b14062f680c6fe-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L467)

<a id="type-b14062f680c6fe-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L475)

<a id="type-b14062f680c6fe-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1248)

<a id="type-b14062f680c6fe-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1467)

<a id="type-b14062f680c6fe-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1689)

<a id="type-b14062f680c6fe-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L1916)

<a id="type-866fc6fd1d2e4b"></a> **`PredicatedTileAccessIteratorResidualLast< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather>`**。

<a id="type-866fc6fd1d2e4b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L692)

<a id="type-866fc6fd1d2e4b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/predicated_tile_access_iterator_residual_last.h#L700)

<a id="type-b84a8c37cf12fa"></a> **`PredicatedTileAccessIteratorTriangularMatrix`**。

<a id="type-b84a8c37cf12fa-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L90)

<a id="type-b84a8c37cf12fa-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L97)

<a id="type-b84a8c37cf12fa-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L99)

<a id="type-b84a8c37cf12fa-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L534)

<a id="type-b84a8c37cf12fa-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L721)

<a id="type-d0abcf9efb9afb"></a> **`PredicatedTileAccessIteratorTriangularMatrix`**。

<a id="type-d0abcf9efb9afb-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L90)

<a id="type-d0abcf9efb9afb-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L97)

<a id="type-d0abcf9efb9afb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L99)

<a id="type-d0abcf9efb9afb-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L534)

<a id="type-d0abcf9efb9afb-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L721)

<a id="type-69f2310fcc8c2a"></a> **`PredicatedTileIterator`**。

<a id="type-69f2310fcc8c2a-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1520)

<a id="type-69f2310fcc8c2a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1527)

<a id="type-69f2310fcc8c2a-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1713)

<a id="type-a9aae381476370"></a> **`PredicatedTileIterator`**。

<a id="type-a9aae381476370-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1520)

<a id="type-a9aae381476370-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1527)

<a id="type-a9aae381476370-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1713)

<a id="type-7ac4acf392cab9"></a> **`PredicatedTileIterator`**。

<a id="type-7ac4acf392cab9-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1520)

<a id="type-7ac4acf392cab9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1527)

<a id="type-7ac4acf392cab9-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1713)

<a id="type-06b9714f2d0836"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-06b9714f2d0836-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L412)

<a id="type-06b9714f2d0836-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L420)

<a id="type-e794f7448bdf58"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-e794f7448bdf58-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L412)

<a id="type-e794f7448bdf58-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L420)

<a id="type-a33d68efc2f534"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-a33d68efc2f534-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L412)

<a id="type-a33d68efc2f534-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L420)

<a id="type-79a85d9b0d09f2"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-79a85d9b0d09f2-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L160)

<a id="type-79a85d9b0d09f2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L167)

<a id="type-79a85d9b0d09f2-bd34c1"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator2dThreadTile<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L189)

<a id="type-a6b17ec878d556"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-a6b17ec878d556-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L160)

<a id="type-a6b17ec878d556-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L167)

<a id="type-a6b17ec878d556-bd34c1"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator2dThreadTile<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L189)

<a id="type-fe44472f5c8a67"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-fe44472f5c8a67-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L160)

<a id="type-fe44472f5c8a67-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L167)

<a id="type-fe44472f5c8a67-bd34c1"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator2dThreadTile<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L189)

<a id="type-40937c2119f220"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-40937c2119f220-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L609)

<a id="type-40937c2119f220-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L617)

<a id="type-8beac8ac0f6d6d"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-8beac8ac0f6d6d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L609)

<a id="type-8beac8ac0f6d6d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L617)

<a id="type-c73b3647b0886b"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-c73b3647b0886b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L609)

<a id="type-c73b3647b0886b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L617)

<a id="type-6daa145c15b34d"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-6daa145c15b34d-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1104)

<a id="type-6daa145c15b34d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1111)

<a id="type-a7fd5b77b15f4d"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-a7fd5b77b15f4d-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1104)

<a id="type-a7fd5b77b15f4d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1111)

<a id="type-541ec8a0d03849"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-541ec8a0d03849-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1104)

<a id="type-541ec8a0d03849-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1111)

<a id="type-8e7a0d68d38182"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-8e7a0d68d38182-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1312)

<a id="type-8e7a0d68d38182-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1319)

<a id="type-69e94a8f86102f"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-69e94a8f86102f-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1312)

<a id="type-69e94a8f86102f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1319)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
