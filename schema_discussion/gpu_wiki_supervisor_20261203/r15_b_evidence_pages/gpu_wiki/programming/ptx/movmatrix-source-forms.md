# movmatrix · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-movmatrix-sync-aligned-m8n8-trans-b16-588594d"></a> **`movmatrix.sync.aligned.m8n8.trans.b16`**。按 warp 矩阵 fragment 的映射在寄存器间移动元素。使用转置片段布局；格式字段按拼写次序为 b16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm75.hpp#L211)

[返回movmatrix 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
