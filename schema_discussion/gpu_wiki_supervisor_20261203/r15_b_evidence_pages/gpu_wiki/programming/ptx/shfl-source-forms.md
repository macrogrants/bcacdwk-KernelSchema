# shfl · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-shfl-sync-bfly-b32-64ec489"></a> **`shfl.sync.bfly.b32`**。掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L190)

<a id="form-shfl-sync-down-b32-9a243a9"></a> **`shfl.sync.down.b32`**。掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_ptx.cuh#L108)

<a id="form-shfl-sync-up-b32-7812848"></a> **`shfl.sync.up.b32`**。掩码内的 warp lane 按索引、偏移或异或掩码交换寄存器。格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_ptx.cuh#L96)

[返回shfl 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
