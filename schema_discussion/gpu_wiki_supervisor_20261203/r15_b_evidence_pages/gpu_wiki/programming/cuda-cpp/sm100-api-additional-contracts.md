# SM100 · 返回值和适用条件

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-fdba018fc47de36"></a> `int4_max`。函数 `int4_max` 返回的量是：在 `t` 的 x/y/z/w 四个分量中取最大值。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/helpers.h#L15)

<a id="contract-9c42d411cb8616e"></a> `int4_min`。函数 `int4_min` 返回的量是：在 `t` 的 x/y/z/w 四个分量中取最小值。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/helpers.h#L20)

<a id="contract-5b840b6d3dfa9d1"></a> `operator *`。函数 `operator *` 返回的量是：`n` 乘以 `N`。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/pow_2.hpp#L61)

<a id="contract-f9f71004ffb88c0"></a> `operator *`。函数 `operator *` 返回的量是：`n` 乘以 `b`。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/pow_2.hpp#L53)

<a id="contract-92f01e6ad8d1668"></a> `operator/`。函数 `operator/` 返回的量是：`a` 右移位数 `b.log2_n`。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/pow_2.hpp#L68)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
