# SM103 primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bf863b1fe06053"></a> **`Sm103BlockScaledConfig`**。

<a id="type-bf863b1fe06053-3e20c3"></a> 缩放表示 `Sm103BlkScaledChunk` 在此特化采用 `Sm103BlockScaledBasicChunk<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L66)

<a id="type-bf863b1fe06053-310c47"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `decltype(tile_to_shape(SfAtom{}, make_shape(int(0),int(0),int(0)),Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm103_blockscaled_layout.hpp#L71)

<a id="type-a7f1d03f0e1e93"></a> **`Sm103BlockScaledConfig`**。

<a id="type-a7f1d03f0e1e93-3e20c3"></a> 缩放表示 `Sm103BlkScaledChunk` 在此特化采用 `Sm103BlockScaledBasicChunk<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm103_blockscaled_layout.hpp#L66)

<a id="type-a7f1d03f0e1e93-310c47"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `decltype(tile_to_shape(SfAtom{}, make_shape(int(0),int(0),int(0)),Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm103_blockscaled_layout.hpp#L71)

[返回SM103 primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1398c80b3)
