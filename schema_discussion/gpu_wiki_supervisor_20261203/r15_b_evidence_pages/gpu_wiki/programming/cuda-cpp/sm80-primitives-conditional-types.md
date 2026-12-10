# SM80 primitives · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-ea9017b0b68b105"></a> `::copy_pred`。排除以下情形（（`Clear_OOB_MN` 必须为真）且（排除以下情形（`Clear_OOB_K` 必须为真）））。 [原特化第 73 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/device/sm80/helpers.cuh#L73)

[返回SM80 primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-d6ede8d8e)
