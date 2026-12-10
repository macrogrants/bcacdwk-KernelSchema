# SM70 gemm · 测试定义要求哪些输入（7）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-4313e7858babe"></a> **`SM70_warp_wmma_row_col_row_f32, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L637)

<a id="case-d7a05fa32cad9"></a> **`SM70_warp_wmma_row_col_row_f32, 32x8x16_32x8x16_32x8x16`**。warp tile 32×8×16；单条指令形状 32×8×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L637)

<a id="case-294a5949b11a5"></a> **`SM70_warp_wmma_row_col_row_f32, 64x64x16_64x64x16_16x16x16`**。warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L561)

<a id="case-b2ab4a165c7ce"></a> **`SM70_warp_wmma_row_col_row_f32, 64x64x16_64x64x16_16x16x16`**。warp tile 64×64×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L561)

<a id="case-dc07c8417a8af"></a> **`SM70_warp_wmma_row_col_row_f32, 64x64x32_64x64x32_16x16x16`**。warp tile 64×64×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L584)

<a id="case-334cf983b35b9"></a> **`SM70_warp_wmma_row_col_row_f32, 64x64x32_64x64x32_16x16x16`**。warp tile 64×64×32；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L584)

<a id="case-d4375cedaef5c"></a> **`SM70_warp_wmma_row_col_row_f32, 8x32x16_8x32x16_8x32x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L665)

<a id="case-d002bd3fd95fa"></a> **`SM70_warp_wmma_row_col_row_f32, 8x32x16_8x32x16_8x32x16`**。warp tile 8×32×16；单条指令形状 8×32×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `float`；A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L665)

<a id="case-52ca023fcd64a"></a> **`SM70_warp_wmma_row_row_col_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L229)

<a id="case-654623758c6ba"></a> **`SM70_warp_wmma_row_row_col_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L229)

<a id="case-c7221582a028a"></a> **`SM70_warp_wmma_row_row_row_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L123)

<a id="case-baa9d18860926"></a> **`SM70_warp_wmma_row_row_row_f16, 16x16x16_16x16x16_16x16x16`**。warp tile 16×16×16；单条指令形状 16×16×16；A 元素 `half_t`；B 元素 `half_t`；C 元素 `half_t`；A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 行主序。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L123)

[返回SM70 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-6239a5767)
