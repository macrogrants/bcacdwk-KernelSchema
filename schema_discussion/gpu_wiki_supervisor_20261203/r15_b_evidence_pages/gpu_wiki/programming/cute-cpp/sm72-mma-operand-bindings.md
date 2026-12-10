# SM72 mma · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-21d61e8a7826eb43"></a> `Wmma`。编译分支 defined(CUTLASS_ARCH_WMMA_SM72_ENABLED)。下列对应各自行号的局部作用域。目标架构采用 SM72（源 74 行）；A 元素采用 `int8_t`（源 67 行）；A 元素采用 `uint8_t`（源 148 行）；B 元素采用 `int8_t`（源 69 行）；B 元素采用 `uint8_t`（源 150 行）；C 元素采用 `int32_t`（源 71 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [wmma_sm72.h，67 行起](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/wmma_sm72.h#L67-L155)

<a id="binding-b87588c364088422"></a> `Wmma`。编译分支 defined(CUTLASS_ARCH_WMMA_SM72_ENABLED)。下列对应各自行号的局部作用域。目标架构采用 SM72（源 76 行）；A 元素采用 `int8_t`（源 69 行）；A 元素采用 `uint8_t`（源 150 行）；B 元素采用 `int8_t`（源 71 行）；B 元素采用 `uint8_t`（源 152 行）；C 元素采用 `int32_t`（源 73 行）。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [wmma_sm72.h，69 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/wmma_sm72.h#L69-L157)

[返回SM72 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-6b9376d68)
