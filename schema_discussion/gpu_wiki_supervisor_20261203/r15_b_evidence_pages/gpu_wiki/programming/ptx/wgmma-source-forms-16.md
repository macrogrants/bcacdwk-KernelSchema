# wgmma · 精确指令变体（16）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-f32-e5m2-e4m3-fd5f2a8"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17861)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-f32-e5m2-e5m2-0ec3d13"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19857)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-s32-s8-s8-0940ce3"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4923)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-s32-s8-s8-satfinite-5586548"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4988)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-s32-s8-u8-6bc97f8"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7035)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-s32-s8-u8-satfinite-82c66fc"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7100)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-s32-u8-s8-b560477"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9147)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-s32-u8-s8-satfinite-6bc8ab1"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9212)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-s32-u8-u8-59029c1"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11259)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k32-s32-u8-u8-satfinite-b967f1c"></a> **`wgmma.mma_async.sync.aligned.m64n96k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11324)

<a id="form-wgmma-mma-async-sync-aligned-m64n96k8-f32-tf32-tf32-bb66112"></a> **`wgmma.mma_async.sync.aligned.m64n96k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×96×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3839)

<a id="form-wgmma-wait-group-ed8f72c"></a> **`wgmma.wait_group`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L69)

<a id="form-wgmma-wait-group-sync-aligned-fa75556"></a> **`wgmma.wait_group.sync.aligned`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L67)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
