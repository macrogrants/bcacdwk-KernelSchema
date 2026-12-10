# SM120 copy · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-f5a4d7c4ca97f05"></a> `::copy`。排除以下情形（（`Clear_OOB_MN` 必须为真）且（排除以下情形（`Clear_OOB_K` 必须为真）））。 [原特化第 40 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/copy.cuh#L40)

[返回SM120 copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-51fd5f3fe)
