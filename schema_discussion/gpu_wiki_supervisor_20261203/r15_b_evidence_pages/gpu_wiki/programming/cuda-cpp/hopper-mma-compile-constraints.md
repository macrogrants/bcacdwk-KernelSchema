# HOPPER mma · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mainloop_mma · `::mma_f16`

<a id="gate-263d884fee6a08f1"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_MAINLOOP_MMA_CUH_` 生效时，`FrgTensorO` 必须满足寄存器存储条件。 [flashinfer@0cb2bc9b 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop_mma.cuh#L41)

## mainloop_mma · `::mma_fp8`

<a id="gate-2113ae20263b7495"></a> 当 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_MAINLOOP_MMA_CUH_` 生效时，`FrgTensorO` 必须满足寄存器存储条件。 [flashinfer@0cb2bc9b 第 39 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_mma.cuh#L39)

[返回HOPPER mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-12878772f)
