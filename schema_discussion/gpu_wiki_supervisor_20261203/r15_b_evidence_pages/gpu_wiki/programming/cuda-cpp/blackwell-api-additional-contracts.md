# BLACKWELL · 返回值和适用条件

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-2411370302c1a5a"></a> `operator *`。函数 `operator *` 返回的量是：`n` 乘以 `N`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/common/pow_2.hpp#L61)

<a id="contract-b169991bb2128dc"></a> `operator *`。函数 `operator *` 返回的量是：`n` 乘以 `b`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/common/pow_2.hpp#L53)

<a id="contract-ec6b1b58a6236a6"></a> `operator/`。函数 `operator/` 返回的量是：`a` 右移位数 `b.log2_n`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/common/pow_2.hpp#L68)

[返回BLACKWELL 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
