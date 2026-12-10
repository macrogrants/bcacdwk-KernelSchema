# PORTABLE · 类型如何绑定到实现（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-21274407f6ce5d"></a> `Epilogue` 通过 `DefaultEpiloguePlanarComplex` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `cutlass::arch::OpClassTensorOp`, `cutlass::arch::Sm75`, `kPartitionsK`, `OutputOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L249)

<a id="body-4c03c3845259ee"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L107)

<a id="body-02dd6c1eab5f20"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L175)

<a id="body-22a113ae5b89a5"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L243)

<a id="body-d544b1bc30e2e3"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L311)

<a id="body-341169f2f10c75"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L379)

<a id="body-f7143c6e7d66c4"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L449)

<a id="body-7934f411c892c7"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L518)

<a id="body-fdc1cf92b23506"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L586)

<a id="body-a8eaeb4f4a7151"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L654)

<a id="body-00756c29fae0cc"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L722)

<a id="body-bb4859355f2907"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L790)

<a id="body-0adaf2fc031238"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L858)

<a id="body-4fb918ed5404e1"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L107)

<a id="body-c86045fc58225b"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L175)

<a id="body-a5d59777abb486"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L243)

<a id="body-f64ba984c825d1"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L311)

<a id="body-d46fc183aaec2d"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L379)

<a id="body-69bd7f8ab886d2"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L449)

<a id="body-549016282b5418"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L518)

<a id="body-3ccb56e3801fba"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L586)

<a id="body-634e0efa2997a9"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L654)

<a id="body-0e36d97d0b944d"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L722)

<a id="body-565875077a6dfb"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L790)

<a id="body-eadc1df83df405"></a> `Epilogue` 通过 `DefaultEpilogueWithReductionTensorOp` 控制回写和归约，模板实参按此版声明的顺序为 `Shape`, `WarpMmaTensorOp`, `kPartitionsK`, `ElementOutput`, `OutputOp`, `ReductionOp`, `kElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L858)

<a id="body-4d620e63ae67ad"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `3`, `3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L103)

<a id="body-bfaac6422fb238"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `3`, `3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L103)

<a id="body-044612aec8ab6c"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L237)

<a id="body-526516969e1062"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L238)

<a id="body-4403f0ef11c91b"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L237)

<a id="body-aecc8b9fe508ec"></a> `HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L237)

<a id="body-e95f3cce211f45"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L238)

<a id="body-b81ff9e0accb19"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L239)

<a id="body-0b0769c48907b6"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L238)

<a id="body-8990d1b7663fa3"></a> `HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementB`, `LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L238)

<a id="body-038dc88cc187dd"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L239)

<a id="body-7612f503843dcf"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L240)

<a id="body-05a40df5c1ed1c"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L239)

<a id="body-dbef8f58a8fe12"></a> `HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementC`, `LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L239)

<a id="body-5092b9d6109721"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementD`, `LayoutD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L240)

<a id="body-e3a573458ebaf8"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementD`, `LayoutD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L241)

<a id="body-ed1f500db0058b"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementD`, `LayoutD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L240)

<a id="body-60f813cb2db148"></a> `HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementD`, `LayoutD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L240)

<a id="body-d5ba7e0bccf3b3"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `2`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L140)

<a id="body-05c09bd6dc52f9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `2`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L171)

<a id="body-830c26b0d33388"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `2`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L140)

<a id="body-695febcd46d2ea"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `2`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L171)

<a id="body-601551ae6e2444"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_slicedk.cu#L64)

<a id="body-d447bf8811246a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_slicedk.cu#L96)

<a id="body-a736b0f2067fe2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L61)

<a id="body-46904954a68f73"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L95)

<a id="body-e76ba0a6e233e1"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L129)

<a id="body-ee4bdbe96e26bc"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L163)

<a id="body-3ca413ab2d67bf"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L198)

<a id="body-c9c8ad3ff239c8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L233)

<a id="body-ec4e6eea1a8cae"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L268)

<a id="body-aa436e7c4ab48f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L303)

<a id="body-70a0adb0f7b75b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L338)

<a id="body-7f87a8d935173a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L373)

<a id="body-6891a3f0070382"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L408)

<a id="body-457c7379dae044"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L443)

<a id="body-1ba235019f4163"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L478)

<a id="body-24e641429de0ea"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L513)

<a id="body-74cdbc3e91f08a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L548)

<a id="body-418c5455b5f8df"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L583)

<a id="body-5bc8dc67afd23d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L618)

<a id="body-61ec4cf066a091"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L653)

<a id="body-0f2229149ccd12"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L688)

<a id="body-846eca141525f2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L723)

<a id="body-745533c55f0f16"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L758)

<a id="body-2107305aeef9c4"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L793)

<a id="body-6c84b76f647ba9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L828)

<a id="body-0cab8f2c9b1267"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L863)

<a id="body-9f362cb8584de5"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L898)

<a id="body-071001c094abba"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L933)

<a id="body-1f256aa3e8287e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L968)

<a id="body-814b0530decb88"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1003)

<a id="body-51fd753ea49e9b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1038)

<a id="body-62b2eb7f84c308"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1073)

<a id="body-ead9607922f153"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1108)

<a id="body-c4e0c101c238ac"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1143)

<a id="body-a0d1b90adc80e8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1178)

<a id="body-a720a5eb44a501"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1213)

<a id="body-695478e9553abe"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1248)

<a id="body-d8254d04cd0566"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1283)

<a id="body-2acc84cc459623"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1318)

<a id="body-9f37272241069e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1353)

<a id="body-605f96602d33fa"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1388)

<a id="body-b22a1c3d2c9f95"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1423)

<a id="body-be9c635b70735a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1458)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
