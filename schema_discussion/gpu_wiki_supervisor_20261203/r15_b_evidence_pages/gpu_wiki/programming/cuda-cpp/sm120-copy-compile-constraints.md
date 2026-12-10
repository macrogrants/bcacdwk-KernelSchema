# SM120 copy · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## copy · `::copy`

<a id="gate-4869ee8d72cbc451"></a> `D 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 35 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/copy.cuh#L35)

<a id="gate-70c73e9e3cce5161"></a> `S 的秩` 必须等于 `Int<3>{}`。 [flashinfer@0cb2bc9b 第 34 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/copy.cuh#L34)

<a id="gate-7bed2f2d7ed96e6c"></a> `S 的 mode 0 长度` 必须等于 `D 的 mode 0 长度`。 [flashinfer@0cb2bc9b 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/copy.cuh#L36)

<a id="gate-0571ecd43fbba19d"></a> `S 的 mode 1 长度` 必须等于 `D 的 mode 1 长度`。 [flashinfer@0cb2bc9b 第 37 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/copy.cuh#L37)

<a id="gate-2893866c1db06e78"></a> `S 的 mode 2 长度` 必须等于 `D 的 mode 2 长度`。 [flashinfer@0cb2bc9b 第 38 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/utils/copy.cuh#L38)

[返回SM120 copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-62ce361ee)
