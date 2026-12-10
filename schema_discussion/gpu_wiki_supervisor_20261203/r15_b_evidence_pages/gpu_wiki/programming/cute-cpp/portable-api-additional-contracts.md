# PORTABLE · 返回值和适用条件

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-4a8213aae313871"></a> `num_digits`。函数 `num_digits` 返回的量是：条件 `(x < 10` 成立时选 `1 : (x < 100 ? 2 : (x < 1000 ? 3 : (x < 10000 ? 4 : (x < 100000 ? 5 : (x < 1000000 ? 6 : (x < 10000000 ? 7 : (x < 100000000 ? 8 : (x < 1000000000 ? 9`，否则选 `10)))))))))`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/util/print.hpp#L48)

[返回PORTABLE 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)
