# setmaxnreg · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-setmaxnreg-dec-sync-aligned-u32-bbe8615"></a> **`setmaxnreg.dec.sync.aligned.u32`**。调整参与 warpgroup 的寄存器预算；增减方向及参与协议决定能否进展。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/reg_reconfig.h#L84)

<a id="form-setmaxnreg-inc-sync-aligned-u32-29e2aa7"></a> **`setmaxnreg.inc.sync.aligned.u32`**。调整参与 warpgroup 的寄存器预算；增减方向及参与协议决定能否进展。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/reg_reconfig.h#L76)

[返回setmaxnreg 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
