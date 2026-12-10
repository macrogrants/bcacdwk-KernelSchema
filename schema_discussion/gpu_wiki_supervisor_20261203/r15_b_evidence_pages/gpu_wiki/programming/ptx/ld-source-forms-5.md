# ld · 精确指令变体（5）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-ld-volatile-global-v2-u64-3c085bb"></a> **`ld.volatile.global.v2.u64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L252)

<a id="form-ld-volatile-global-v4-b32-08b8a4a"></a> **`ld.volatile.global.v4.b32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 b32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L58)

<a id="form-ld-volatile-global-v4-f32-7ae4782"></a> **`ld.volatile.global.v4.f32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/allreduce/fuse_allreduce_rmsnorm_low_latency.h#L348)

<a id="form-ld-volatile-global-v4-u32-ab66731"></a> **`ld.volatile.global.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L33)

<a id="form-ld-volatile-shared-v2-u64-845fb4c"></a> **`ld.volatile.shared.v2.u64`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 2；格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L30)

<a id="form-ld-volatile-shared-v4-f32-e914467"></a> **`ld.volatile.shared.v4.f32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L226)

<a id="form-ld-volatile-shared-v4-u32-f768324"></a> **`ld.volatile.shared.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L181)

<a id="form-ld-volatile-sys-global-u64-78734ef"></a> **`ld.volatile.sys.global.u64`**。从指定地址空间读到寄存器。格式字段按拼写次序为 u64。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/op128.h#L333)

<a id="form-ld-volatile-v4-u32-b15a1c5"></a> **`ld.volatile.v4.u32`**。从指定地址空间读到寄存器。该形式的向量宽或重复数为 4；格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ll_a2a__funcs.h#L201)

[返回ld 专题](operand-and-synchronization-contracts.md#memory) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-memory-guide.md#category-0ce000a65)
