# SM90 primitives · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-218975e5e520ce2"></a> `::kernel_mha`。编译分支 !(IS_MLA)，前项的 else 分支，编译分支 GENERATE_CUBIN 生效时，此断言仅把非空字符串作为布尔条件，字符串地址转为真；其中的诊断文字本身没有阻止实例化。 [原特化第 1600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L1600)

[返回SM90 primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-767a0c528)
