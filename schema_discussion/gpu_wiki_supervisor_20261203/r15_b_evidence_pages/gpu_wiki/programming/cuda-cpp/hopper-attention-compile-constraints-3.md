# HOPPER attention · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## utils · `CopyAtom`

<a id="gate-8213fdf2b09506c7"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [flash-attention@6f644f9e 第 461 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L461)

<a id="gate-0b41d1b92c0ae44f"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [flash-attention@6f644f9e 第 462 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L462)

<a id="gate-6210bc036b747654"></a> `typename Fragment::value_type 的字节数` 必须等于 `1`。 [flash-attention@6f644f9e 第 524 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/utils.h#L524)

[返回HOPPER attention 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-12878772f)
