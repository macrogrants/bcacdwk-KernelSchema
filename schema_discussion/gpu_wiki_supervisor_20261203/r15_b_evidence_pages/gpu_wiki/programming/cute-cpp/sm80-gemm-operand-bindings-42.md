# SM80 gemm · 操作数、布局与 tile 的绑定（42）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-f375c92b997ef2f7"></a> `SM80_warp_gemm_sparse_tensor_op_crosswise_tf32 / 64x32x64_32x16x64_16x8x16`。编译分支 defined(CUTLASS_ARCH_SPARSE_MMA_SM80_SUPPORTED)。元素类型采用 `tfloat32_t`；C 元素采用 `float`；单条指令形状采用 16×8×16；A 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element>::value, 32>`；B 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element>::value, 32>`；形状采用 32×16×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_sparse_sm80.cu，793 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L793-L799)

<a id="binding-063cb5d167b81d15"></a> `SM80_warp_gemm_sparse_tensor_op_crosswise_tf32 / 64x64x64_32x32x64_16x8x16`。编译分支 defined(CUTLASS_ARCH_SPARSE_MMA_SM80_SUPPORTED)。元素类型采用 `tfloat32_t`；C 元素采用 `float`；单条指令形状采用 16×8×16；A 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element>::value, 32>`；B 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element>::value, 32>`；形状采用 32×32×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_sparse_sm80.cu，772 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sparse_sm80.cu#L772-L778)

<a id="binding-17e742130bccacc9"></a> `SM80_warp_gemm_sparse_tensor_op_crosswise_tf32 / 64x64x64_32x32x64_16x8x16`。编译分支 defined(CUTLASS_ARCH_SPARSE_MMA_SM80_SUPPORTED)。元素类型采用 `tfloat32_t`；C 元素采用 `float`；单条指令形状采用 16×8×16；A 的存储布局采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element>::value, 32>`；B 的存储布局采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element>::value, 32>`；形状采用 32×32×64。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [gemm_sparse_sm80.cu，772 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sparse_sm80.cu#L772-L778)

[返回SM80 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-dee710a99)
