# redux · 精确指令变体

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-redux-sync-add-s32-9129aa3"></a> **`redux.sync.add.s32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L201)

<a id="form-redux-sync-max-nan-f32-5449ac7"></a> **`redux.sync.max.NaN.f32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L398)

<a id="form-redux-sync-max-abs-nan-f32-d872fc9"></a> **`redux.sync.max.abs.NaN.f32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L1050)

<a id="form-redux-sync-max-abs-f32-96063dc"></a> **`redux.sync.max.abs.f32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L233)

<a id="form-redux-sync-max-f32-fa7cb0c"></a> **`redux.sync.max.f32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L229)

<a id="form-redux-sync-max-s32-4a62e63"></a> **`redux.sync.max.s32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L206)

<a id="form-redux-sync-max-u32-a6ee168"></a> **`redux.sync.max.u32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L215)

<a id="form-redux-sync-min-nan-f32-b7373f1"></a> **`redux.sync.min.NaN.f32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L403)

<a id="form-redux-sync-min-abs-f32-b0cd32d"></a> **`redux.sync.min.abs.f32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L235)

<a id="form-redux-sync-min-f32-4ac622a"></a> **`redux.sync.min.f32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 f32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L231)

<a id="form-redux-sync-min-s32-d7cecae"></a> **`redux.sync.min.s32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 s32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L211)

<a id="form-redux-sync-min-u32-7dc4db5"></a> **`redux.sync.min.u32`**。在给定成员掩码内进行 warp 归约。格式字段按拼写次序为 u32。 [定版拼写位置](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L219)

[返回redux 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
