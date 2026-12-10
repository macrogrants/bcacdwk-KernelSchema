# BLACKWELL collective · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## fmha_common · `::gemm_reset_zero_acc`

<a id="gate-370748d2da905d60"></a> 同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [cutlass@e8ecfad7 第 46 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/fmha_common.hpp#L46)

<a id="gate-1ff16ab5d83d8b1a"></a> 同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [flashinfer@0cb2bc9b 第 72 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/fmha_common.hpp#L72)

<a id="gate-3f28e9d27f3dda90"></a> 同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [cutlass@f3fde583 第 46 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/fmha_common.hpp#L46)

<a id="gate-9618f3530467bd2a"></a> 同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [cutlass@73c59c05 第 46 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/77_blackwell_fmha/collective/fmha_common.hpp#L46)

[返回BLACKWELL collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-077de0d4e)
