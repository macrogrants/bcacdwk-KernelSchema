# PORTABLE · 类型如何绑定到实现（4）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-8f0bc34a686c90"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L618)

<a id="body-e1508002ab903c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L653)

<a id="body-578014f782bbfe"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L688)

<a id="body-f9fce1ea3aabd8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L723)

<a id="body-f0dd5da9ef8700"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L758)

<a id="body-afcb5e9bd1fd76"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L793)

<a id="body-97a64d8d982c4b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L828)

<a id="body-9bfea346ff217f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L863)

<a id="body-0873b96e818aef"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L898)

<a id="body-c2cfaef16c46fe"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L933)

<a id="body-1b1fd264911b3e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L968)

<a id="body-156dc1a6bb9460"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1003)

<a id="body-c9d3deb1007f84"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1038)

<a id="body-650ae2f928749c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1073)

<a id="body-56d42bd7484d66"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1108)

<a id="body-c4d367c4545ccc"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1143)

<a id="body-702cb5a256b008"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1178)

<a id="body-e545bd9860347b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1213)

<a id="body-884ec7bda59e21"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1248)

<a id="body-cfef08726a8b72"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1283)

<a id="body-ab4d009e98d07a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1318)

<a id="body-67893873b03ef8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1353)

<a id="body-e4eac5eb9cc8b2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1388)

<a id="body-6fecb86141d4a5"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1423)

<a id="body-d4a5336e24a12d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1458)

<a id="body-56f9e5634d537c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1493)

<a id="body-aaabb09ce68b53"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1528)

<a id="body-7c400863bff05a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1563)

<a id="body-54c42c291ced55"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1598)

<a id="body-c3558f73b84f88"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1633)

<a id="body-489f48af6951d6"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1668)

<a id="body-997a23dce12f7a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1703)

<a id="body-cf22f4894441a7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1738)

<a id="body-e138dc5505614f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1773)

<a id="body-ec616fa1e136cf"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1808)

<a id="body-9f9c86025c492f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1843)

<a id="body-4c120d61e8bd90"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1878)

<a id="body-663fa911bbb40c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1913)

<a id="body-ee8f69245d41ce"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1948)

<a id="body-80f4a3da9706a5"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L1983)

<a id="body-3b421046add3ad"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2018)

<a id="body-96e07627d2b295"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2053)

<a id="body-b81f799bf24578"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2088)

<a id="body-21313cc0bbb2c9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2123)

<a id="body-1a07e8eac80259"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2158)

<a id="body-5f825949349565"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2193)

<a id="body-79a9f8e6a020dd"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2228)

<a id="body-f2a44fce20999e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2263)

<a id="body-13d7b85ece4290"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2298)

<a id="body-507c5091afebcb"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2333)

<a id="body-e692d1d0671ccd"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2368)

<a id="body-179ca97073e2eb"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2403)

<a id="body-b4ab5b6fd05630"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2438)

<a id="body-2cc41dc73fc6f7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2473)

<a id="body-a4d99a66c9b7b0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2508)

<a id="body-192c907c7d3048"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2543)

<a id="body-789a2571cac104"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2578)

<a id="body-edd326db8e58ce"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2613)

<a id="body-97b6f1628bfb9b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2648)

<a id="body-59c996a425b853"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2683)

<a id="body-af74b92e1f0fb2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2718)

<a id="body-2cdb6aa2b3f508"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2753)

<a id="body-b7462f16457af9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2788)

<a id="body-e87fb2109b88e2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2823)

<a id="body-da5f631c9e27cb"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2858)

<a id="body-2ddfc104cc13e5"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2893)

<a id="body-183f6f74be57ea"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2928)

<a id="body-7c76f477fd5c8d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2963)

<a id="body-98bf9c1116f7d6"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L2998)

<a id="body-f31cc71e951c38"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3035)

<a id="body-8a75642191c78b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3072)

<a id="body-20f0675081eff1"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3109)

<a id="body-0d76b839a1494a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3146)

<a id="body-b52de523068619"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3183)

<a id="body-1c3c068d8b6970"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3220)

<a id="body-0dda29b7ae20cb"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3257)

<a id="body-e3abe1f061af5d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3294)

<a id="body-abbcf734a451d9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3331)

<a id="body-ae2fc0a900271c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3368)

<a id="body-10bd173290a896"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3405)

<a id="body-860c0389b6d9f9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3442)

<a id="body-a2a38f31817ac7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3479)

<a id="body-1455c561351b6c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3512)

<a id="body-ee98e07afcabef"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3545)

<a id="body-5fad6d76b15bd9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3580)

<a id="body-20ae22199985e5"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3615)

<a id="body-54496df930bee8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3650)

<a id="body-c119e09c46c55f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3685)

<a id="body-a0935e6c1ec7a7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3720)

<a id="body-b877a6a0c94b24"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L3755)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
