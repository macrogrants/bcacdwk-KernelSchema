# SM70 gemm · 操作数、布局与 tile 的绑定（10）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-9240074ddd4c41af"></a> `SM70_warp_wmma_row_col_row_f32 / 32x8x16_32x8x16_32x8x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；单条指令形状采用 32×8×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；warp tile采用 32×8×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，639 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L639-L646)

<a id="binding-6c643f2988a22be7"></a> `SM70_warp_wmma_row_col_row_f32 / 64x64x16_64x64x16_16x16x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；单条指令形状采用 16×16×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，563 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L563-L570)

<a id="binding-37d157701b0ef9d0"></a> `SM70_warp_wmma_row_col_row_f32 / 64x64x16_64x64x16_16x16x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；单条指令形状采用 16×16×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；warp tile采用 64×64×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，563 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L563-L570)

<a id="binding-f67deb3c5a86fe59"></a> `SM70_warp_wmma_row_col_row_f32 / 64x64x32_64x64x32_16x16x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；单条指令形状采用 16×16×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，586 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L586-L593)

<a id="binding-cab54ca96accad5b"></a> `SM70_warp_wmma_row_col_row_f32 / 64x64x32_64x64x32_16x16x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；单条指令形状采用 16×16×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；warp tile采用 64×64×32。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，586 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L586-L593)

<a id="binding-ad69d6f75abb218e"></a> `SM70_warp_wmma_row_col_row_f32 / 8x32x16_8x32x16_8x32x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；单条指令形状采用 8×32×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；warp tile采用 8×32×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，667 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L667-L674)

<a id="binding-eb5e1e171570ae93"></a> `SM70_warp_wmma_row_col_row_f32 / 8x32x16_8x32x16_8x32x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `float`；单条指令形状采用 8×32×16；A 的存储布局采用 行主序；B 的存储布局采用 列主序；C 的存储布局采用 行主序；warp tile采用 8×32×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，667 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L667-L674)

<a id="binding-c576a28a9bfeb58f"></a> `SM70_warp_wmma_row_row_col_f16 / 16x16x16_16x16x16_16x16x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；单条指令形状采用 16×16×16；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 列主序；warp tile采用 16×16×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，231 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L231-L238)

<a id="binding-e9a56ffc0b0804e5"></a> `SM70_warp_wmma_row_row_col_f16 / 16x16x16_16x16x16_16x16x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；单条指令形状采用 16×16×16；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 列主序；warp tile采用 16×16×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，231 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L231-L238)

<a id="binding-7693a42715445a70"></a> `SM70_warp_wmma_row_row_row_f16 / 16x16x16_16x16x16_16x16x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；单条指令形状采用 16×16×16；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；warp tile采用 16×16×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，125 行起](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L125-L132)

<a id="binding-4d610e55e2c47a1a"></a> `SM70_warp_wmma_row_row_row_f16 / 16x16x16_16x16x16_16x16x16`。编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)。A 元素采用 `half_t`；B 元素采用 `half_t`；C 元素采用 `half_t`；单条指令形状采用 16×16×16；A 的存储布局采用 行主序；B 的存储布局采用 行主序；C 的存储布局采用 行主序；warp tile采用 16×16×16。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [wmma_sm70.cu，125 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L125-L132)

[返回SM70 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-94e9adf3e)
