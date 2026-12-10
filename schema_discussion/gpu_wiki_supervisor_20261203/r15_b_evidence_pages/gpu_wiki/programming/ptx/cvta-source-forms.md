# cvta · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-cvta-global-u64-c884748"></a> **`cvta.global.u64`**。在 generic 和具体空间的地址表示间转换。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/arch/copy_sm90_desc.hpp#L330)

<a id="form-cvta-shared-u64-4fcaafd"></a> **`cvta.shared.u64`**。在 generic 和具体空间的地址表示间转换。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L84)

<a id="form-cvta-to-shared-u64-304730f"></a> **`cvta.to.shared.u64`**。在 generic 和具体空间的地址表示间转换。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L25)

[返回cvta 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
