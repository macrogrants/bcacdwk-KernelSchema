# SM72 mma · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-9156030d48e17d9"></a> `Wmma`。旧版生成头的源码视图 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [原特化第 l00113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00113)

<a id="pred-59a846dd8f96f3f"></a> `Wmma`。旧版生成头的源码视图 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [原特化第 l00192 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm72_8h_source.html#l00192)

[返回SM72 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-63765599e)
