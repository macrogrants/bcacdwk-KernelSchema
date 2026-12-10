# PORTABLE · 类型如何绑定到实现（3）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-6ad117e506a4a7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1493)

<a id="body-86a69c8b47211b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1528)

<a id="body-deab45bf5c0d9f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1563)

<a id="body-48a9913b088d7a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1598)

<a id="body-5385ab04599829"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1633)

<a id="body-a1f832eeafd013"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1668)

<a id="body-19961975070f3a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1703)

<a id="body-95d98580879af6"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1738)

<a id="body-bb3125984dd5ec"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1773)

<a id="body-b6925f73457d1f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1808)

<a id="body-a44aef8a798233"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1843)

<a id="body-8e4c17f7e11de9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1878)

<a id="body-0f120f9e9cc040"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1913)

<a id="body-fc9c60792eba89"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1948)

<a id="body-83b6793ec672fc"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L1983)

<a id="body-d97f87d105bf09"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2018)

<a id="body-01099d6e364972"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2053)

<a id="body-f68e05808ecb9c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2088)

<a id="body-d6916728480a4d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2123)

<a id="body-19f128f1769d6d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2158)

<a id="body-7914a4f5a0f80b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2193)

<a id="body-f88c1e8af9fa38"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2228)

<a id="body-55c97b442d52c7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2263)

<a id="body-64e53f93cb66dc"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2298)

<a id="body-a39f34ab8e2608"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2333)

<a id="body-bd7fbf6e2508a0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2368)

<a id="body-cdb6ef90f87d8e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2403)

<a id="body-96f865151e2681"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2438)

<a id="body-67204594693277"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2473)

<a id="body-71cd0056867610"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2508)

<a id="body-b10ebdf0b14d4e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2543)

<a id="body-cbadd43c595997"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2578)

<a id="body-8878f2351a9900"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2613)

<a id="body-cf89892c93ca67"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2648)

<a id="body-9261c6eaa376a6"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2683)

<a id="body-1a77eebe302cc2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2718)

<a id="body-1e23c3478660e7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2753)

<a id="body-7092e1edb879a1"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2788)

<a id="body-03f70ef4498992"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2823)

<a id="body-c7a663cc7f03c7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2858)

<a id="body-14c7d4bbb8e80e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2893)

<a id="body-7cc5aa2e7a413b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2928)

<a id="body-9f2825b333ea11"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2963)

<a id="body-1165ccb0c7aca6"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L2998)

<a id="body-2d43f12d658930"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3035)

<a id="body-d60c69f0c236b0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3072)

<a id="body-4f29da1ce631d4"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3109)

<a id="body-2dfaa39865bbf6"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3146)

<a id="body-1cd71df620a1bd"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3183)

<a id="body-f583df27dc13df"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3220)

<a id="body-ed5ef81968e034"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3257)

<a id="body-761eb77b21dcab"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3294)

<a id="body-719936b6430156"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3331)

<a id="body-7865284ef86987"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3368)

<a id="body-3c18de416cbd4b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3405)

<a id="body-032b2994fe6300"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3442)

<a id="body-efc293bb235747"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3479)

<a id="body-50c6f34869fede"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3512)

<a id="body-157834170bf5ee"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3545)

<a id="body-8c613b598cb22d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3580)

<a id="body-e707955cc58c56"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3615)

<a id="body-2068fc81afa8c4"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3650)

<a id="body-0a5c90fd720f82"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3685)

<a id="body-dab78e7dfb4173"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3720)

<a id="body-289694c87d09c6"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3755)

<a id="body-94b608c303b73f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3790)

<a id="body-a3760eafd34fce"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3825)

<a id="body-18e9e0a5b17f99"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3858)

<a id="body-33bdbbdc7a33a0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3889)

<a id="body-f14dc5ed2c88e2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3920)

<a id="body-9246f51c36077b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3951)

<a id="body-f92b8764f8be4f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L3982)

<a id="body-c798f4c366d8b8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_slicedk.cu#L64)

<a id="body-3d9e5364c887cf"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_slicedk.cu#L96)

<a id="body-2b7b005b56e49f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L61)

<a id="body-a08292576456a2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L95)

<a id="body-cc55dd427fa0b8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L129)

<a id="body-3d2d42c943b36b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L163)

<a id="body-9b6b6743de0c99"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L198)

<a id="body-83adff2dbe5e8a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L233)

<a id="body-3bb595755a4384"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L268)

<a id="body-505d889650c39d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L303)

<a id="body-55624c81db99c1"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L338)

<a id="body-f29c5c49de309b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L373)

<a id="body-61f6ab5668746e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L408)

<a id="body-b766d1535aa33e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L443)

<a id="body-ca67e9e6348234"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L478)

<a id="body-b0f86b90142822"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L513)

<a id="body-cebf7c2b76c5aa"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L548)

<a id="body-e0354f18c61d22"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L583)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
