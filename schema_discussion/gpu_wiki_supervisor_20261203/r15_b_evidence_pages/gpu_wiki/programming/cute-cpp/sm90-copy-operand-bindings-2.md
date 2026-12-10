# SM90 copy · 操作数、布局与 tile 的绑定（2）

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-7914bd14dc5ba0ef"></a> `Copy_Traits<SM90_TMA_STORE_PTR, NumBitsPerTMA>`。目标视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`；参照视图采用 `SrcLayout`；源端视图采用 `Layout<Shape<_1,NumBitsPerTMA>>`。按对应层级选择形状，分别检查坐标顺序、tile 边缘和各操作数的 stride。 [copy_traits_sm90_tma.hpp，433 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L433-L437)

[返回SM90 copy 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-28819e579)
