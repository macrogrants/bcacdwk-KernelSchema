# SM90 · 返回值和适用条件

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-ad0f3c329a775d1"></a> `ceil_log2`。函数 `ceil_log2` 返回的量是：条件 `n <= 1` 成立时选 `0`，否则选 `1 + ceil_log2((n + 1) / 2)`。 [源中定义](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/utils/math.hpp#L42)

[返回SM90 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
