# PORTABLE · 类型如何绑定到实现（7）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-d3573fb2c5454f"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L552)

<a id="body-3dda46d311bd57"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L587)

<a id="body-560960dac4c7ad"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L622)

<a id="body-557d089774764e"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L657)

<a id="body-f009148471a430"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L692)

<a id="body-ad0e4aa2192648"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L727)

<a id="body-072d94775e38db"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L762)

<a id="body-ed532020927372"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L797)

<a id="body-1b64793f732384"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L832)

<a id="body-17587fc6f92749"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L867)

<a id="body-d61506f04bc52e"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L902)

<a id="body-8cedcf05a4c726"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L937)

<a id="body-f23f7e7a42c85c"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L972)

<a id="body-2ec29480534b34"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1007)

<a id="body-b08b35e6c5701a"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1042)

<a id="body-563c2243dc838a"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1077)

<a id="body-2e516a4768da10"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1112)

<a id="body-ba64203351c16c"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1147)

<a id="body-cd56067bbfd994"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1182)

<a id="body-ad9b33390aeef8"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1217)

<a id="body-6900e94f61f5b7"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1252)

<a id="body-174c89dbbbdbb1"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1287)

<a id="body-eb0c8b5142b4b3"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1322)

<a id="body-161321be8cd6e2"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1357)

<a id="body-26cf276acfc934"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1392)

<a id="body-e3ba06225817f1"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1427)

<a id="body-b9e35fc7433d9d"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1462)

<a id="body-8e8340559d48ad"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1497)

<a id="body-868e2816cc586c"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1532)

<a id="body-5f663e16fb8a21"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1567)

<a id="body-463bb4cac9f176"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1602)

<a id="body-b90a64c3e9ded4"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1637)

<a id="body-7682f92e526da6"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1672)

<a id="body-5fab72d9c5a80e"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1707)

<a id="body-1bffda4a25d949"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1742)

<a id="body-ad6536b9ce3902"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1777)

<a id="body-dd127d19aa0a92"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1812)

<a id="body-ece30f4084879c"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1847)

<a id="body-c6feafaed51f97"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1882)

<a id="body-7d077ddc026b13"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1917)

<a id="body-4e5e59d3395d00"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1952)

<a id="body-f3e29ecd52abc9"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L1987)

<a id="body-3a2e87f50c3e09"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2022)

<a id="body-2741a55a79668f"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2057)

<a id="body-93a3f7503a82cf"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2092)

<a id="body-99f1eebbc6b612"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2127)

<a id="body-0cf8c62f6d20ec"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2162)

<a id="body-bc6ab87507bc84"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2197)

<a id="body-0ad9ff92b4f312"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2232)

<a id="body-10b8c8489b1145"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2267)

<a id="body-0ca80cbeea7336"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2302)

<a id="body-28314697d41e87"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2337)

<a id="body-6f49747ee5766e"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2372)

<a id="body-d4d918366a86ff"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2407)

<a id="body-c3ed504c63d202"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2442)

<a id="body-1df7c5d4dd4f66"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2477)

<a id="body-34b7716cf2aa3f"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2512)

<a id="body-f35382ace78bb4"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2547)

<a id="body-79626a557cc85d"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2582)

<a id="body-70b70c02438b53"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2617)

<a id="body-98fd096d07d0b1"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2652)

<a id="body-e5ebbf2f23fdb0"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2687)

<a id="body-56b1ae2b9dc3b9"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2722)

<a id="body-b52ee84a410458"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2757)

<a id="body-d405e3a78d9a54"></a> `MmaCore` 通过 `DefaultSparseMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse.cu#L2792)

<a id="body-2d8daf56b83856"></a> `OptimizedSingleGroupKernel` 通过 `DefaultConv2dGroupFprop` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementInputA`, `LayoutInputA`, `ElementInputB`, `LayoutInputB`, `ElementOutput`, `LayoutOutput`, `ElementAccumulator`, `MMAOp`, `SmArch`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOp`, `SwizzleThreadBlock`, `NumStages`, `cutlass::arch::OpMultiplyAdd`, `cutlass::conv::GroupMode::kSingleGroup`, `cutlass::conv::IteratorAlgorithm::kOptimized`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L152)

<a id="body-81ead4fb92fc35"></a> `OptimizedSingleGroupKernel` 通过 `DefaultConv2dGroupFprop` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementInputA`, `LayoutInputA`, `ElementInputB`, `LayoutInputB`, `ElementOutput`, `LayoutOutput`, `ElementAccumulator`, `MMAOp`, `SmArch`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOp`, `SwizzleThreadBlock`, `NumStages`, `cutlass::arch::OpMultiplyAdd`, `cutlass::conv::GroupMode::kSingleGroup`, `cutlass::conv::IteratorAlgorithm::kOptimized`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/42_ampere_tensorop_group_conv/ampere_tensorop_group_conv.cu#L152)

<a id="body-757f971abba747"></a> `ReduceGemmSplitKShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `4`, `64`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L141)

<a id="body-df3f1ccca14789"></a> `ReduceGemmSplitKShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `4`, `64`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L141)

<a id="body-bf17b9f4c23b5e"></a> `ReduceVectorSplitKShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `256`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L157)

<a id="body-4ebe4cc0fe7e97"></a> `ReduceVectorSplitKShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `256`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/23_ampere_gemm_operand_reduction_fusion/ampere_gemm_operand_reduction_fusion.cu#L157)

<a id="body-4422bc1ecd2b0e"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm50` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/22_quaternion_conv/quaternion_conv.cu#L70)

<a id="body-bec1381cc14d83"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm50` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/22_quaternion_conv/quaternion_conv.cu#L70)

<a id="body-6498e04c1f1889"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L94)

<a id="body-e2f88bd2a757f5"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L94)

<a id="body-4df89a9350c163"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm70` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/06_splitK_gemm/splitk_gemm.cu#L142)

<a id="body-30291604581c56"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm70` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L154)

<a id="body-319ebcb075064d"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm70` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L154)

<a id="body-ff8e8981832c90"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm70` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/06_splitK_gemm/splitk_gemm.cu#L142)

<a id="body-2a6a0c54c7df80"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm70` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/07_volta_tensorop_gemm/volta_tensorop_gemm.cu#L154)

<a id="body-0076140908baaf"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm75` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L76)

<a id="body-50ff5ad4f7411a"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm75` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L162)

<a id="body-736a0c4d82f9a1"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm75` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L153)

<a id="body-5b109a311a974c"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm75` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L153)

<a id="body-e3f978eb1532f6"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm75` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L162)

<a id="body-897f832d770c4d"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm75` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/12_gemm_bias_relu/gemm_bias_relu.cu#L76)

<a id="body-5df29083bfc849"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm75` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/09_turing_tensorop_conv2dfprop/turing_tensorop_conv2dfprop.cu#L162)

<a id="body-aaf3bdcfe9b520"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm75` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/08_turing_tensorop_gemm/turing_tensorop_gemm.cu#L153)

<a id="body-f2cbfd5f224684"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/26_ampere_wgrad_mainloop_fusion/ampere_wgrad_mainloop_fusion.cu#L90)

<a id="body-aeb458fd452276"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/18_ampere_fp64_tensorop_affine2_gemm/ampere_fp64_tensorop_affine2_gemm.cu#L96)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
