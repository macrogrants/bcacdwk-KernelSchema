# SM80 · 类型如何绑定到实现（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-b60a84a4111426"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L126)

<a id="body-197145040262be"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L154)

<a id="body-7774ee8e350d0a"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L182)

<a id="body-f394a168555c2d"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L268)

<a id="body-d42e9dbbc9f0c5"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L69)

<a id="body-61fc332ea92c34"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L97)

<a id="body-8d905d1478e68e"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L126)

<a id="body-a2a01bea0815a9"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L154)

<a id="body-36fc12ba23903c"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L182)

<a id="body-4828fc6e8188c0"></a> `MmaTensorOp` 通过 `DefaultMmaComplexTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::ComplexTransform::kNone`, `cutlass::ComplexTransform::kNone`, `cutlass::arch::OpMultiplyAddGaussianComplex`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_gaussian_complex_sm80.cu#L268)

<a id="body-596cb8e6bc388c"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L70)

<a id="body-77f17b74cd9cc0"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L90)

<a id="body-fe902a454b1fff"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L114)

<a id="body-5926827f04604b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L134)

<a id="body-a87edf8289548c"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L158)

<a id="body-12ba9f5d4a2ac1"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L178)

<a id="body-0cc5a5ec2565ec"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L202)

<a id="body-4e46a5ba47216e"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L222)

<a id="body-6b59e4c5f968bf"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L246)

<a id="body-898bef1058c2e7"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L270)

<a id="body-d7d9a5f783eba8"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L294)

<a id="body-9bdeb1fb80d772"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L318)

<a id="body-32d35f9d6d2181"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L342)

<a id="body-195f2105aeb231"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L366)

<a id="body-8f2a0c971e731a"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L70)

<a id="body-1b344921ff1cff"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L90)

<a id="body-cdaebf48c713f1"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L114)

<a id="body-4aff9647620d62"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L134)

<a id="body-b1a17a48b26b3c"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L158)

<a id="body-c44a63b489b0d0"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L178)

<a id="body-ca8c7286eb5c0b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L202)

<a id="body-27791bee305098"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L222)

<a id="body-f58e9e222623d8"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L246)

<a id="body-22282c0fcd9e42"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L270)

<a id="body-1bb30caa4e0a6e"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L294)

<a id="body-27dbeb5ac77c9d"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L318)

<a id="body-d49ce88e4d6a8b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L342)

<a id="body-ea2e6b3611dadb"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddMixedInputUpcast`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_mixed_input_sm80.cu#L366)

<a id="body-a4b22c327b8b4b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L742)

<a id="body-509dc33e2ebd4f"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L763)

<a id="body-0414f6967bcc4b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L784)

<a id="body-7176555f7e4ef6"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L805)

<a id="body-f00654dab69751"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L826)

<a id="body-eaf76ac1df1cbe"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L847)

<a id="body-88ee177b9b5afb"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L868)

<a id="body-00bb037d9023ac"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L889)

<a id="body-334c045b1a0b96"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L910)

<a id="body-969721fd93820d"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L931)

<a id="body-01d3c6227c353e"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L952)

<a id="body-c8952912014fe6"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L973)

<a id="body-e9930feff8e46b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L994)

<a id="body-60240b6b6ecaef"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1015)

<a id="body-e2775e6bc95a79"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1036)

<a id="body-9f08ecabee8f34"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1057)

<a id="body-d905a114f1fdfc"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1078)

<a id="body-85cd4cbd0bc7aa"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1099)

<a id="body-78f7fc3485dc66"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1120)

<a id="body-fc7885b503e161"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1141)

<a id="body-1ba6baadb2772b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1162)

<a id="body-fbf7425f8ea0e0"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1183)

<a id="body-d6783538d685ad"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1204)

<a id="body-2fc729b04cc29f"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1225)

<a id="body-4082aed37c7318"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1246)

<a id="body-9f165548dfe635"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1267)

<a id="body-9c6154e2049920"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1288)

<a id="body-011f02bbc9ff7f"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1309)

<a id="body-165ffb6fdd798c"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1330)

<a id="body-7e22fa4cc196c6"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1351)

<a id="body-f643f6da0c5f53"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1523)

<a id="body-a5700215068342"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1544)

<a id="body-e5e2d43a0a7c75"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1565)

<a id="body-6ed9b28eb64396"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1586)

<a id="body-341e57813ad4d8"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1607)

<a id="body-590e5b04fc3f59"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L742)

<a id="body-70a809da6345f4"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L763)

<a id="body-de8ec018b187e5"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L784)

<a id="body-dff814ec5fa325"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L805)

<a id="body-392b45000c9986"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L826)

<a id="body-4d0e389af6a2a1"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L847)

<a id="body-12004069aa9791"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L868)

<a id="body-e0032f03b31459"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L889)

<a id="body-1fad0e9fe4ca8e"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L910)

<a id="body-995243c3678752"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L931)

<a id="body-ca24ec92f40a8d"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L952)

<a id="body-2256b82a4f0c67"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L973)

<a id="body-9ca7e40ed3fca0"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L994)

<a id="body-3c09400bfc9916"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1015)

<a id="body-2c1dd9343b7474"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1036)

<a id="body-b533bc9f437101"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1057)

<a id="body-92aff44428287e"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1078)

[返回SM80 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
