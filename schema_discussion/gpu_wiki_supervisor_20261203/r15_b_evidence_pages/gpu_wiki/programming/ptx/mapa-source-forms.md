# mapa · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-mapa-shared-cluster-u32-c3fdda2"></a> **`mapa.shared::cluster.u32`**。在同一 cluster 内将地址映射到指定 CTA。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/barrier.h#L493)

<a id="form-mapa-u64-fa4ab42"></a> **`mapa.u64`**。在同一 cluster 内将地址映射到指定 CTA。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L966)

[返回mapa 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
