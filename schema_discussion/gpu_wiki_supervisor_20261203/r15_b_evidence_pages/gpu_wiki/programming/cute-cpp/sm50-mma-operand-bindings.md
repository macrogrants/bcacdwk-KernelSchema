# SM50 mma · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-cfb1df03f59bf893"></a> `Mma`。下列对应各自行号的局部作用域。元素类型采用 `Quaternion<float>`（源 413 行）；C 元素采用 `Element`（源 414 行）；C 元素采用 `complex<double>`（源 279 行）；形状采用 1×1×1（源 277 行）。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，277 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L277-L414)

<a id="binding-6bf4ef1d2a1f0bb5"></a> `Mma< gemm::GemmShape<1, 1, 1>, 1, complex<double>, LayoutA, double, LayoutB, complex<double>, LayoutC, OpMultiplyAdd>`。C 元素采用 `complex<double>`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，316 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L316-L318)

<a id="binding-fff1b66b7f3b310e"></a> `Mma< gemm::GemmShape<1, 1, 1>, 1, complex<float>, LayoutA, complex<float>, LayoutB, complex<float>, LayoutC, OpMultiplyAdd>`。C 元素采用 `complex<float>`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，158 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L158-L160)

<a id="binding-a34e11436995e415"></a> `Mma< gemm::GemmShape<1, 1, 1>, 1, complex<float>, LayoutA, float, LayoutB, complex<float>, LayoutC, OpMultiplyAdd>`。C 元素采用 `complex<float>`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，199 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L199-L201)

<a id="binding-b2b90d02e396a93e"></a> `Mma< gemm::GemmShape<1, 1, 1>, 1, double, LayoutA, complex<double>, LayoutB, complex<double>, LayoutC, OpMultiplyAdd>`。C 元素采用 `complex<double>`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，353 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L353-L355)

<a id="binding-a1c88284eaac4811"></a> `Mma< gemm::GemmShape<1, 1, 1>, 1, float, LayoutA, complex<float>, LayoutB, complex<float>, LayoutC, OpMultiplyAdd>`。C 元素采用 `complex<float>`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，238 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L238-L240)

<a id="binding-9367ec5d5a6fb1fb"></a> `Mma<gemm::GemmShape<1, 1, 1>, 1, double, LayoutA, double, LayoutB, double, LayoutC, OpMultiplyAdd>`。C 元素采用 `double`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，91 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L91-L93)

<a id="binding-112dd04a5c59c3e7"></a> `Mma<gemm::GemmShape<1, 1, 1>, 1, float, LayoutA, float, LayoutB, float, LayoutC, OpMultiplyAdd>`。C 元素采用 `float`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，63 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L63-L65)

<a id="binding-4c2683f0d67d8646"></a> `Mma<gemm::GemmShape<1, 1, 1>, 1, half_t, LayoutA, half_t, LayoutB, float, LayoutC, OpMultiplyAdd>`。C 元素采用 `float`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，383 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L383-L385)

<a id="binding-7e469499ff6eac8b"></a> `Mma<gemm::GemmShape<1, 1, 1>, 1, int, LayoutA, int, LayoutB, int, LayoutC, OpMultiplyAdd>`。C 元素采用 `int`；形状采用 1×1×1。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [mma_sm50.h，120 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/mma_sm50.h#L120-L122)

[返回SM50 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-af4ac366c)
