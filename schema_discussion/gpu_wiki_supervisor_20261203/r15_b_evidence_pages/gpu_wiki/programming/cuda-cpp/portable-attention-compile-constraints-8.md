# PORTABLE attention · 编译时的形状与类型条件（8）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## workspace · `::fill_workspace`

<a id="gate-c5bb7600b0dec0be"></a> 当 `编译分支 !defined(__CUDACC_RTC__)` 生效时，以下任选一项：（`T 的字节数` 必须等于 `4`）；（`T 的字节数` 必须等于 `2`）；（`T 的字节数` 必须等于 `1`）。 [cutlass@71275920 第 99 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/workspace.h#L99)

[返回PORTABLE attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
