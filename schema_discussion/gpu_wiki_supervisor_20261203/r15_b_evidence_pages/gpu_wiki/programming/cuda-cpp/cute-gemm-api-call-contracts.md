# cute-gemm · 按真实参数检查库调用

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-e973be50ff020"></a> **`CUTLASS_ASSERT`**（`PredicateVector::computeStorageOffset`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `idx < kPredicates`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/predicate_vector.h#L157)

<a id="api-1dce412901ab5"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/predicate_vector.h#L190)

<a id="api-41ec0e038d35f"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/predicate_vector.h#L196)

<a id="api-58e763874c250"></a> **`CUTLASS_ASSERT`**（`PredicatedTileAccessIteratorParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `desc.advance_rank == 0 &#124;&#124; desc.advance_rank == 1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_params.h#L253)

<a id="api-3b484670aa401"></a> **`CUTLASS_ASSERT`**（`PredicatedTileAccessIteratorParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `desc.element_size_bits > 0`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/predicated_tile_access_iterator_params.h#L252)

<a id="api-c01e5252acd51"></a> **`CUTLASS_ASSERT`**（`PredicatedTileIteratorDirect2dConvParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `threadblock_output_shape.column() != 0`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_params.h#L313)

<a id="api-129f29b528bea"></a> **`CUTLASS_ASSERT`**（`PredicatedTileIteratorDirect2dConvParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `threadblock_output_shape.row() != 0`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_params.h#L307)

<a id="api-5d22330cd022c"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `GemmShape<16, 8, 4>`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L499)

<a id="api-596a6d837ccc7"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `GemmShape<16, 8, 4>`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddGaussianComplex`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L567)

<a id="api-aef6bb60eaa3f"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L102)

<a id="api-5f23b91a1325b"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddGaussianComplex`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L172)

<a id="api-7926c3ce4e35b"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplexFastF32`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L431)

<a id="api-65f7bf52ef948"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L236)

<a id="api-e0ef74690e51b"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddFastBF16`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L300)

<a id="api-f412bc53e10ed"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddFastF16`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L364)

<a id="api-22adaa1ed0129"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L501)

<a id="api-bedbbc218ba5e"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L514)

<a id="api-b22c420d41fa4"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L569)

<a id="api-cc3ae8e816862"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L582)

<a id="api-da8a257f5cebc"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/core_io.h#L216)

<a id="api-4e010065983c7"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/core_io.h#L218)

<a id="api-c0939cb203687"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/core_io.h#L219)

<a id="api-95424a75f6697"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/core_io.h#L220)

<a id="api-90c88e8b2aba4"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L110)

<a id="api-d38fe9f2a0367"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L126)

<a id="api-1dc4852c4a7e2"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L196)

<a id="api-315bc6b192f03"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L261)

<a id="api-3bb7fabf5414c"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L325)

<a id="api-ba5675c36a451"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L389)

<a id="api-d4280e554f5f8"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L456)

<a id="api-72986993bc592"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L523)

<a id="api-b53eb1614be8e"></a> **`MatrixShape`**。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L591)

<a id="api-6c36593edeeb1"></a> **`MatrixShape`**（`DefaultMmaTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_tensor_op.h#L105)

<a id="api-5bd5c6bd74c35"></a> **`MatrixShape`**（`DefaultMmaTensorOpWmma`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_wmma_tensor_op.h#L109)

<a id="api-be9b131a44aad"></a> **`MatrixShape`**（`DefaultMmaWithReductionTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_with_reduction_tensor_op.h#L78)

<a id="api-be249f480c0dc"></a> **`MatrixShape`**（`DefaultSparseMmaTensorOp`）。以行和列两个维度表达矩阵形状。模板选择 `1`, `1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L151)

<a id="api-4c6de182b0e84"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, RealElementA, cutlass::layout::RowMajor, RealElementB, cutlass::layout::ColumnMajor, RealElementC, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L115)

<a id="api-92ab317cdcf74"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, RealElementA, cutlass::layout::RowMajor, RealElementB, cutlass::layout::ColumnMajor, RealElementC, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L185)

<a id="api-6bedef1166dde"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, bfloat16_t, cutlass::layout::RowMajor, bfloat16_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L314)

<a id="api-dbb49b53ed660"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, half_t, cutlass::layout::RowMajor, half_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L378)

<a id="api-cca5d096c0373"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L250)

<a id="api-e472cbac2c933"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L445)

<a id="api-29e77abc8575a"></a> **`MmaTensorOpPolicy`**。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::SparseMma< InstructionShape_, 32, tfloat32_t, cutlass::layout::RowMajor, tfloat32_t, cutlass::layout::ColumnMajor, float, cutlass::layout::RowMajor, arch::OpMultiplyAdd >`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L101)

<a id="api-d5654bdf63047"></a> **`MmaTensorOpPolicy`**（`DefaultMmaTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_tensor_op.h#L100)

<a id="api-874a9f5d44065"></a> **`MmaTensorOpPolicy`**（`DefaultMmaTensorOpWmma`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Wmma< InstructionShape_, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_wmma_tensor_op.h#L99)

<a id="api-c4e84e0781ec6"></a> **`MmaTensorOpPolicy`**（`DefaultMmaWithReductionTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::Mma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_with_reduction_tensor_op.h#L73)

<a id="api-2dfd2f0cffa9d"></a> **`MmaTensorOpPolicy`**（`DefaultSparseMmaTensorOp`）。绑定 warp 矩阵指令、几何与数据布局策略。模板选择 `cutlass::arch::SparseMma<InstructionShape_, 32, ElementA, cutlass::layout::RowMajor, ElementB, cutlass::layout::ColumnMajor, ElementC, cutlass::layout::RowMajor, Operator_>`, `cutlass::MatrixShape<1, 1>`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_sparse_tensor_op.h#L146)

<a id="api-1b400a0f97241"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `XEngine`, `XLayout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/axpby.hpp#L50)

<a id="api-682d26295a058"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `XEngine`, `XLayout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/axpby.hpp#L67)

<a id="api-7630e7555b8af"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `YEngine`, `YLayout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/axpby.hpp#L52)

<a id="api-d290d10c8733a"></a> **`Tensor`**（`::axpby`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `YEngine`, `YLayout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/axpby.hpp#L69)

<a id="api-498d4c954f2a5"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/clear.hpp#L48)

<a id="api-29cf7db18e0b9"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/clear.hpp#L59)

<a id="api-1eb01d288d59c"></a> **`Tensor`**（`::clear`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/clear.hpp#L61)

<a id="api-e2306f39ca9ff"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/fill.hpp#L47)

<a id="api-db086c8bf9e27"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/fill.hpp#L59)

<a id="api-44ad8586212d0"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/fill.hpp#L69)

<a id="api-7e7f704e01825"></a> **`Tensor`**（`::fill`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/fill.hpp#L82)

<a id="api-697c24a44dc98"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L49)

<a id="api-d9a881141886e"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L60)

<a id="api-3cef372fa69bf"></a> **`Tensor`**（`::for_each`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L72)

<a id="api-4e4cedd867310"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn1`, `LayoutIn1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L133)

<a id="api-14740bdc14dec"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn1`, `LayoutIn1`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L150)

<a id="api-ccca7c03f2a33"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn2`, `LayoutIn2`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L134)

<a id="api-8e20d1e596121"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn2`, `LayoutIn2`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L151)

<a id="api-65b18779e9967"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn`, `LayoutIn`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L106)

<a id="api-9c3bc8eff785c"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineIn`, `LayoutIn`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L119)

<a id="api-7b78ae65d6489"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L135)

<a id="api-293dba693196c"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `EngineOut`, `LayoutOut`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L152)

<a id="api-5668dd380080e"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L85)

<a id="api-5e6cb18f515b5"></a> **`Tensor`**（`::transform`）。依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲。模板选择 `Engine`, `Layout`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/algorithm/tensor_algorithms.hpp#L97)

<a id="api-6f5c4372b630c"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord activation_extent`）。按构造参数次序记录四维张量坐标。实参 `{N, H, W, C}`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L245)

<a id="api-ac768362e9702"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord filter_extent`）。按构造参数次序记录四维张量坐标。实参 `{K, R, S, C / groups}`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L252)

<a id="api-a4e7792bc1801"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_a_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L533)

<a id="api-cb9c998b55b97"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_b_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L547)

<a id="api-e262981a70b40"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord implicit_gemm_tensor_c_extent`）。按构造参数次序记录四维张量坐标。无显式数据实参。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L561)

<a id="api-1211f02402262"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord output_extent`）。按构造参数次序记录四维张量坐标。实参 `{N, P, Q, K}`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L259)

<a id="api-95e265799dea1"></a> **`Tensor4DCoord`**（`::cutlass::Tensor4DCoord padding`）。按构造参数次序记录四维张量坐标。实参 `{pad_h, pad_h, pad_w, pad_w}`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv2d_problem_size.h#L287)

<a id="api-b213154c8f2d1"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator*`）。按构造参数次序记录四维张量坐标。实参 `Base::operator*(b)`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_coord.h#L139)

<a id="api-1c931088d740f"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator+`）。按构造参数次序记录四维张量坐标。实参 `Base::operator+(b)`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_coord.h#L127)

<a id="api-6e242850e5958"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator-`）。按构造参数次序记录四维张量坐标。实参 `Base::operator-(b)`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_coord.h#L133)

<a id="api-9e3e7c10bd06a"></a> **`Tensor4DCoord`**（`Tensor4DCoord::operator/`）。按构造参数次序记录四维张量坐标。实参 `Base::operator/(b)`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_coord.h#L145)

<a id="api-75f3ac7c24fdf"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord activation_extent`）。按构造参数次序记录五维张量坐标。实参 `{N, D, H, W, C}`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L247)

<a id="api-698d04ec5be2f"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord filter_extent`）。按构造参数次序记录五维张量坐标。实参 `{K, T, R, S, C}`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L254)

<a id="api-6699ae04ea5c6"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_a_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L409)

<a id="api-c434f1a117e31"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_b_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L423)

<a id="api-ec34ad3733e59"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord implicit_gemm_tensor_c_extent`）。按构造参数次序记录五维张量坐标。无显式数据实参。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L437)

<a id="api-7c234ee768c27"></a> **`Tensor5DCoord`**（`::cutlass::Tensor5DCoord output_extent`）。按构造参数次序记录五维张量坐标。实参 `{N, Z, P, Q, K}`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/conv3d_problem_size.h#L261)

<a id="api-b1c498b2b7096"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator*`）。按构造参数次序记录五维张量坐标。实参 `Base::operator*(b)`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_coord.h#L286)

<a id="api-538e782e49330"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator+`）。按构造参数次序记录五维张量坐标。实参 `Base::operator+(b)`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_coord.h#L274)

<a id="api-34ff713138512"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator-`）。按构造参数次序记录五维张量坐标。实参 `Base::operator-(b)`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_coord.h#L280)

<a id="api-4b970a8ef2660"></a> **`Tensor5DCoord`**（`Tensor5DCoord::operator/`）。按构造参数次序记录五维张量坐标。实参 `Base::operator/(b)`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/tensor_coord.h#L292)

<a id="api-eb837def58e15"></a> **`smem_ptr`**（`::make_smem_ptr`）。把给定地址标记为 shared 存储空间的指针，不能作为 global 地址直接使用。模板选择 `Iterator`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer.hpp#L175)

<a id="api-aa99d46d0f537"></a> **`smem_ptr`**（`::operator<<`）。把给定地址标记为 shared 存储空间的指针，不能作为 global 地址直接使用。模板选择 `T`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer.hpp#L295)

<a id="api-0cfb708f0a52a"></a> **`smem_ptr`**（`::print`）。把给定地址标记为 shared 存储空间的指针，不能作为 global 地址直接使用。模板选择 `T`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer.hpp#L276)

<a id="api-160d58dedf716"></a> **`smem_ptr`**（`::recast_ptr`）。把给定地址标记为 shared 存储空间的指针，不能作为 global 地址直接使用。模板选择 `P`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer.hpp#L209)

<a id="api-88b17767f101d"></a> **`smem_ptr`**（`is_smem<smem_ptr<P>>`）。把给定地址标记为 shared 存储空间的指针，不能作为 global 地址直接使用。模板选择 `P`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer.hpp#L163)

<a id="api-a18fd719b9628"></a> **`smem_ptr`**（`smem_ptr`）。把给定地址标记为 shared 存储空间的指针，不能作为 global 地址直接使用。模板选择 `P`。 [实际使用处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer.hpp#L157)

[返回cute-gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
