# SM70 · 类型如何绑定到实现（1）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-c8b1ab9a8374e2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L59)

<a id="body-2e6f8b25f4eb4d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L92)

<a id="body-f1b23b3e5969dc"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L125)

<a id="body-72261e7eb2210e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L158)

<a id="body-6bd0a69aaa9f57"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L223)

<a id="body-9ac62b28946247"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L256)

<a id="body-1b8f4d662679b3"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L289)

<a id="body-957ae62a9f3ecb"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L321)

<a id="body-c3cf209dd2711c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L354)

<a id="body-65a17d86cf12ac"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L387)

<a id="body-09aa1662852850"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L420)

<a id="body-932571a5615934"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L485)

<a id="body-0f69161343761f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L59)

<a id="body-c5f9d5a8436848"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L92)

<a id="body-5216dd1a6ea012"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L125)

<a id="body-80219f92fe7a01"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L158)

<a id="body-59961c386be213"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L223)

<a id="body-e388772bece573"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L256)

<a id="body-32d71050e17ca5"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L289)

<a id="body-e0d8594d53495f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L321)

<a id="body-7cf328975b6d11"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L354)

<a id="body-91f1efe623b973"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L387)

<a id="body-a78886c3737089"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L420)

<a id="body-a1a4fc5844acd9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L485)

<a id="body-f7219bb8c70484"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L67)

<a id="body-9b7b3a75bd2360"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L102)

<a id="body-bf2c4fc430bd96"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L138)

<a id="body-1913a24b723325"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L177)

<a id="body-b5fd8538f2c85b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L216)

<a id="body-f5316f3666cf02"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L260)

<a id="body-913357a4e6eb81"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L295)

<a id="body-cbe05edefa7dd2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L330)

<a id="body-cbc224a612f135"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L367)

<a id="body-2d2e28db4e6d6a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L404)

<a id="body-98c23a61f87b60"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L71)

<a id="body-ca0b4d68910990"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L108)

<a id="body-2a478b8e152126"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L141)

<a id="body-4c8312e3e37e7b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L179)

<a id="body-8d411c3f207488"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L212)

<a id="body-130e3083ed4b36"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L249)

<a id="body-578491c7c6d5d0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L282)

<a id="body-958be5f64959a7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L320)

<a id="body-70a0d46b98a6d0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L357)

<a id="body-b2e04b5729d177"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L395)

<a id="body-1bf30e15d9f713"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L433)

<a id="body-7d0f5392c19fa8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L468)

<a id="body-eb856b7e89a818"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L502)

<a id="body-cfa12e2a7f20ac"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L539)

<a id="body-625556691c0c47"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L576)

<a id="body-5aaf1df1c3a821"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L613)

<a id="body-c4cf58e2356c3e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L646)

<a id="body-8340a34a0db567"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L679)

<a id="body-91cca27182697e"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L716)

<a id="body-a679f90cc8ff5c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L753)

<a id="body-8475c0338ef49b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L67)

<a id="body-fdc1bbc365a17a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L102)

<a id="body-694d0518923074"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L138)

<a id="body-a9351964827270"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L177)

<a id="body-4ce6196be141e9"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L216)

<a id="body-cd5e2685acd15a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L260)

<a id="body-0c1271b3bdd1c8"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L295)

<a id="body-61d9ccce7426f0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L330)

<a id="body-07d76da1f4a41d"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L367)

<a id="body-fca08df97404d0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_singlestage_wmma_sm70.cu#L404)

<a id="body-30e1439d0ad585"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L71)

<a id="body-be6cc42224f630"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L108)

<a id="body-4628dd5d85161a"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L141)

<a id="body-38beaed56ee3a7"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L179)

<a id="body-43839146335b27"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L212)

<a id="body-81118526d0cb1f"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L249)

<a id="body-14698f1e74fee1"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L282)

<a id="body-03130730caf630"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L320)

<a id="body-6c69f878dbcacb"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L357)

<a id="body-e9355c5fea945b"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L395)

<a id="body-d415df1c52d927"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L433)

<a id="body-5cf97bd3df0ea4"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L468)

<a id="body-37896bec33dee2"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L502)

<a id="body-92ba2ac0e6723c"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L539)

<a id="body-ade45eace32041"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L576)

<a id="body-3c5742805ccf78"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L613)

<a id="body-7e490785039ce6"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L646)

<a id="body-36662c93996be1"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L679)

<a id="body-fcd272d840a059"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L716)

<a id="body-b7576e8d795b05"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassWmmaTensorOp`, `kStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_wmma_sm70.cu#L753)

<a id="body-890eb757dcd8c0"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `OperatorShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L191)

<a id="body-284d2dfd4a4969"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `OperatorShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L453)

<a id="body-ff03233f483f64"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `OperatorShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L191)

<a id="body-90c4db58ee49e3"></a> `MmaCore` 通过 `DefaultMmaCore` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ThreadblockShape`, `WarpShape`, `OperatorShape`, `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L453)

<a id="body-62346ff68c1437"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kM>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L297)

<a id="body-bdaf387fbd182f"></a> `DefaultMmaCore`。`IteratorThreadMapA` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `layout::PitchLinearShape<Shape::kK, Shape::kM>`, `kThreads`, `layout::PitchLinearShape<4, 8>`, `kAccessSizeInBits / sizeof_bits<ElementA>::value`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L452)

[返回SM70 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
