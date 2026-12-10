# SM80 · 类型如何绑定到实现（3）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-d0c48a71519f51"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1099)

<a id="body-6fb20753e71247"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1120)

<a id="body-3dd6ccb1641f4a"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1141)

<a id="body-97c617eb9d589d"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1162)

<a id="body-2b60df8bf1385c"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1183)

<a id="body-4b9e315090c3c4"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1204)

<a id="body-90109fd14d6356"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1225)

<a id="body-4ad5f619e76322"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1246)

<a id="body-b7218aaf297d19"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1267)

<a id="body-455328fbafb6f4"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1288)

<a id="body-344c14c8336d55"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1309)

<a id="body-29e44c91cadd43"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1330)

<a id="body-b9942b7d183392"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1351)

<a id="body-20b34092cf4cbd"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1523)

<a id="body-e4286c841ee106"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1544)

<a id="body-7297559d870b04"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1565)

<a id="body-f2b533646d44fd"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1586)

<a id="body-e207ad86dcd630"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1607)

<a id="body-857824a4e064fc"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L699)

<a id="body-a0965e505825e3"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L721)

<a id="body-2a0e68c5762342"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1369)

<a id="body-22988d640b3bf0"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1388)

<a id="body-59ef93aa00bae8"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1407)

<a id="body-026c0ae7293fcd"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1426)

<a id="body-5169f8b7fcf79a"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1445)

<a id="body-09e1c752c40ac2"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1464)

<a id="body-e2c59b155d572e"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1483)

<a id="body-6035a5f7ada833"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm80.cu#L1502)

<a id="body-7119e399293938"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L699)

<a id="body-02d96bb5b83ced"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L721)

<a id="body-58adeb75bc289d"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1369)

<a id="body-795561d2d74686"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1388)

<a id="body-30e6c4e3f84538"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1407)

<a id="body-39f7e6ed7bdf9d"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1426)

<a id="body-ccc9c464fa1ab7"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1445)

<a id="body-9e31cbb616e97b"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1464)

<a id="body-f296e31664b139"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1483)

<a id="body-6d8e92232414ae"></a> `MmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAdd`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm80.cu#L1502)

<a id="body-3f7807d3e2b8eb"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L445)

<a id="body-c916332baec09b"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L466)

<a id="body-49c99afad0bcdf"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L487)

<a id="body-247570833a89e5"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L508)

<a id="body-4729807608dee1"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L529)

<a id="body-529384e10d47ec"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L550)

<a id="body-726148a9cae587"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L571)

<a id="body-3c939248509ed8"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L592)

<a id="body-e4e936f4aaa91c"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L613)

<a id="body-07331e7b8e3f7d"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L970)

<a id="body-d91836b1717284"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L991)

<a id="body-36bcf2fd159e2c"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1012)

<a id="body-7e4b4fa84235e9"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1033)

<a id="body-60eba82ed120f0"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1054)

<a id="body-06a826c8370862"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1075)

<a id="body-1618a1c587f041"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1096)

<a id="body-2355d8e9bba5e5"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1117)

<a id="body-a135e3b79ed6c5"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1138)

<a id="body-b564773592973b"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L445)

<a id="body-fc36376e225d7d"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L466)

<a id="body-fca41e461be2a9"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L487)

<a id="body-7f1261ca849a4b"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L508)

<a id="body-ccc2f051cdba6c"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L529)

<a id="body-f7b4c786db4a61"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L550)

<a id="body-75e457205e2271"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L571)

<a id="body-9277eb0f405a66"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L592)

<a id="body-074e417c3aeb99"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L613)

<a id="body-a0ff889653d8e4"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L970)

<a id="body-b09ee4ab085dc3"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L991)

<a id="body-81cb9d76a68b16"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1012)

<a id="body-e9a3cd595637b2"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1033)

<a id="body-14f3e3da2767fa"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1054)

<a id="body-85477a49d599bb"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1075)

<a id="body-1afe04fca76436"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1096)

<a id="body-41f4942c0f3467"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1117)

<a id="body-bcdc51ec3297ac"></a> `MmaTensorOp` 通过 `DefaultSparseMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementC`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L1138)

<a id="body-af67a3c280b954"></a> `Mma` 通过 `DefaultMmaPlanarComplexMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `8`, `ElementB`, `LayoutB`, `8`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `cutlass::arch::Sm80`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_planar_complex_sm80.cu#L61)

<a id="body-0f6471c2454caf"></a> `Mma` 通过 `DefaultMmaPlanarComplexMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `8`, `ElementB`, `LayoutB`, `8`, `ElementC`, `LayoutC`, `cutlass::arch::OpClassTensorOp`, `cutlass::arch::Sm80`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_planar_complex_sm80.cu#L61)

<a id="body-ad2f1826a2cad0"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_sm80.cu#L10)

<a id="body-bdf28f671c78f7"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_bf16_softcap_sm80.cu#L10)

<a id="body-1f6a7cf016f2ac"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_sm80.cu#L10)

<a id="body-cc3ac8d10afa91"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_bf16_softcap_sm80.cu#L10)

<a id="body-5f244a8062466b"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_sm80.cu#L10)

<a id="body-60255d30c227e5"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 256, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim256_bf16_softcap_sm80.cu#L10)

<a id="body-26e591be3b8f9b"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_sm80.cu#L10)

<a id="body-0df9f52c0907b2"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 64, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim64_bf16_softcap_sm80.cu#L10)

<a id="body-a454fee252660b"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_sm80.cu#L10)

<a id="body-cb5d562ae2d375"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::bfloat16_t, 96, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim96_bf16_softcap_sm80.cu#L10)

<a id="body-7c71a624b6f820"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 128, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_sm80.cu#L10)

<a id="body-0b460e6696ce41"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 128, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim128_fp16_softcap_sm80.cu#L10)

<a id="body-92c3dac2ead72a"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 192, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_sm80.cu#L10)

<a id="body-f8e6f97edcfb18"></a> 在 `run_mha_bwd_` 实例中显式绑定 `80, cutlass::half_t, 192, true`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_bwd_hdim192_fp16_softcap_sm80.cu#L10)

[返回SM80 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
