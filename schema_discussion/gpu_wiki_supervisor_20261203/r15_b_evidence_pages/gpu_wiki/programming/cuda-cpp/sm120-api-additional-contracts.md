# SM120 · 返回值和适用条件

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-108f36b34091a61"></a> `quantize_weight_e4m3_for_pass`。函数 `quantize_weight_e4m3_for_pass` 返回的量是：条件 `(pass == 0)` 成立时选 `quantize_e4m3_byte(x)`，否则选 `quantize_e4m3_residual_byte(x)`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/common/scale_mma.cuh#L105)

[返回SM120 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
