# bar · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-bar-arrive-db4cbef"></a> **`bar.arrive`**。参与线程到达、等待或在 barrier 上归约。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L308)

<a id="form-bar-sync-6642f34"></a> **`bar.sync`**。参与线程到达、等待或在 barrier 上归约。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L287)

[返回bar 专题](operand-and-synchronization-contracts.md#synchronization) · [GPU Wiki 目录](../../README.md)
