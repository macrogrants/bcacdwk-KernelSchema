# prefetch · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-prefetch-const-tensormap-b87237e"></a> **`prefetch.const.tensormap`**。对所列缓存层发出预取提示；工作集和随后的 load 另行核对。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L261)

<a id="form-prefetch-global-l1-5ab312a"></a> **`prefetch.global.L1`**。对所列缓存层发出预取提示；工作集和随后的 load 另行核对。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/epilogue_predicated_tile_iterator.h#L316)

<a id="form-prefetch-global-l2-174911e"></a> **`prefetch.global.L2`**。对所列缓存层发出预取提示；工作集和随后的 load 另行核对。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy.hpp#L103)

<a id="form-prefetch-param-tensormap-4fb4d82"></a> **`prefetch.param.tensormap`**。对所列缓存层发出预取提示；工作集和随后的 load 另行核对。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/tma.h#L266)

<a id="form-prefetch-tensormap-3d9927e"></a> **`prefetch.tensormap`**。对所列缓存层发出预取提示；工作集和随后的 load 另行核对。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm90_desc.hpp#L310)

[返回prefetch 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
