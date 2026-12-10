# SM60 · 类型如何绑定到实现（2）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-286a05dd1400f5"></a> `Mma`。`TransposeMma` 通过 `Mma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `GemmShapeTranspose<Shape>`, `half_t`, `layout::LayoutTranspose<LayoutB>::type`, `half_t`, `layout::LayoutTranspose<LayoutA>::type`, `half_t`, `layout::ColumnMajor`, `arch::OpMultiplyAdd`, `bool`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L1125)

<a id="body-1f6794af500194"></a> `Mma`。`TransposeMma` 通过 `Mma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `GemmShapeTranspose<Shape>`, `half_t`, `layout::LayoutTranspose<LayoutB>::type`, `half_t`, `layout::LayoutTranspose<LayoutA>::type`, `half_t`, `layout::ColumnMajor`, `arch::OpMultiplyAdd`, `bool`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L1125)

[返回SM60 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
