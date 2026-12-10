# wgmma · 精确指令变体（12）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-s32-s8-u8-d646256"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L19816)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-s32-s8-u8-satfinite-763995d"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L19916)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-s32-u8-s8-5c4b8e7"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22988)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-s32-u8-s8-satfinite-f672429"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L23088)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-s32-u8-u8-99c1362"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L26160)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-s32-u8-u8-satfinite-f415e3c"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L26260)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k8-f32-tf32-tf32-4ecfc13"></a> **`wgmma.mma_async.sync.aligned.m64n208k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L14366)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k16-f16-f16-f16-0ece62e"></a> **`wgmma.mma_async.sync.aligned.m64n216k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L2453)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k16-f32-bf16-bf16-f67ecdc"></a> **`wgmma.mma_async.sync.aligned.m64n216k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L10510)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k16-f32-f16-f16-8ff43b8"></a> **`wgmma.mma_async.sync.aligned.m64n216k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L6310)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k32-f16-e4m3-e4m3-218ece2"></a> **`wgmma.mma_async.sync.aligned.m64n216k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L33516)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k32-f16-e4m3-e5m2-9411351"></a> **`wgmma.mma_async.sync.aligned.m64n216k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L40544)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k32-f16-e5m2-e4m3-07cc243"></a> **`wgmma.mma_async.sync.aligned.m64n216k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L47572)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k32-f16-e5m2-e5m2-922ccd5"></a> **`wgmma.mma_async.sync.aligned.m64n216k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L54600)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k32-f32-e4m3-e4m3-2f2a14d"></a> **`wgmma.mma_async.sync.aligned.m64n216k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L33677)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k32-f32-e4m3-e5m2-de2c5e8"></a> **`wgmma.mma_async.sync.aligned.m64n216k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L40705)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k32-f32-e5m2-e4m3-5c12af9"></a> **`wgmma.mma_async.sync.aligned.m64n216k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L47733)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k32-f32-e5m2-e5m2-62dd80b"></a> **`wgmma.mma_async.sync.aligned.m64n216k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L54761)

<a id="form-wgmma-mma-async-sync-aligned-m64n216k8-f32-tf32-tf32-d214b0e"></a> **`wgmma.mma_async.sync.aligned.m64n216k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×216×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L14575)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k16-f16-f16-f16-e056f57"></a> **`wgmma.mma_async.sync.aligned.m64n224k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L2608)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k16-f32-bf16-bf16-21da8c9"></a> **`wgmma.mma_async.sync.aligned.m64n224k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L10732)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k16-f32-f16-f16-20e340e"></a> **`wgmma.mma_async.sync.aligned.m64n224k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L6532)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-f16-e4m3-e4m3-63240d0"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L33878)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-f16-e4m3-e5m2-9f14c8e"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L40906)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-f16-e5m2-e4m3-d9ce676"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L47934)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-f16-e5m2-e5m2-0416959"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L54962)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-f32-e4m3-e4m3-449069f"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L34040)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-f32-e4m3-e5m2-1aaf4c9"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L41068)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-f32-e5m2-e4m3-f63b828"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L48096)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-f32-e5m2-e5m2-1977560"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L55124)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-s32-s8-s8-784cbe4"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16846)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-s32-s8-s8-satfinite-d3e29c7"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16951)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-s32-s8-u8-d779b50"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L20018)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-s32-s8-u8-satfinite-9ac11d4"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L20123)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-s32-u8-s8-219df01"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L23190)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-s32-u8-s8-satfinite-b80e289"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L23295)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-s32-u8-u8-77fe196"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L26362)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k32-s32-u8-u8-satfinite-39779af"></a> **`wgmma.mma_async.sync.aligned.m64n224k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L26467)

<a id="form-wgmma-mma-async-sync-aligned-m64n224k8-f32-tf32-tf32-883137e"></a> **`wgmma.mma_async.sync.aligned.m64n224k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×224×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L14790)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k16-f16-f16-f16-8726a42"></a> **`wgmma.mma_async.sync.aligned.m64n232k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L2764)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k16-f32-bf16-bf16-7bbfc88"></a> **`wgmma.mma_async.sync.aligned.m64n232k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L10958)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k16-f32-f16-f16-136edd1"></a> **`wgmma.mma_async.sync.aligned.m64n232k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L6758)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k32-f16-e4m3-e4m3-1b88e81"></a> **`wgmma.mma_async.sync.aligned.m64n232k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L34245)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k32-f16-e4m3-e5m2-75ee07a"></a> **`wgmma.mma_async.sync.aligned.m64n232k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L41273)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k32-f16-e5m2-e4m3-ac7e693"></a> **`wgmma.mma_async.sync.aligned.m64n232k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L48301)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k32-f16-e5m2-e5m2-6fa763f"></a> **`wgmma.mma_async.sync.aligned.m64n232k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L55329)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k32-f32-e4m3-e4m3-bd48f30"></a> **`wgmma.mma_async.sync.aligned.m64n232k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L34413)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k32-f32-e4m3-e5m2-4f62f82"></a> **`wgmma.mma_async.sync.aligned.m64n232k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L41441)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k32-f32-e5m2-e4m3-42b0a20"></a> **`wgmma.mma_async.sync.aligned.m64n232k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L48469)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k32-f32-e5m2-e5m2-f0c4d09"></a> **`wgmma.mma_async.sync.aligned.m64n232k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L55497)

<a id="form-wgmma-mma-async-sync-aligned-m64n232k8-f32-tf32-tf32-45b4b24"></a> **`wgmma.mma_async.sync.aligned.m64n232k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L15009)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k16-f16-f16-f16-d599792"></a> **`wgmma.mma_async.sync.aligned.m64n240k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L2925)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k16-f32-bf16-bf16-932a0c7"></a> **`wgmma.mma_async.sync.aligned.m64n240k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L11190)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k16-f32-f16-f16-5f2bd04"></a> **`wgmma.mma_async.sync.aligned.m64n240k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L6990)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-f16-e4m3-e4m3-d3d7ba6"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L34623)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-f16-e4m3-e5m2-d5e409c"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L41651)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-f16-e5m2-e4m3-38a350a"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L48679)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-f16-e5m2-e5m2-dc1fb8a"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L55707)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-f32-e4m3-e4m3-bbeae17"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L34792)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-f32-e4m3-e5m2-c012190"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L41820)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-f32-e5m2-e4m3-8a9b93a"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L48848)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-f32-e5m2-e5m2-57086a3"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L55876)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-s32-s8-s8-4a5067c"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L17058)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-s32-s8-s8-satfinite-a82901e"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L17168)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-s32-s8-u8-00fe0bc"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L20230)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-s32-s8-u8-satfinite-5c30ab2"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L20340)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-s32-u8-s8-e5fffd0"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L23402)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-s32-u8-s8-satfinite-35c84a5"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L23512)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-s32-u8-u8-c759ca8"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L26574)

<a id="form-wgmma-mma-async-sync-aligned-m64n240k32-s32-u8-u8-satfinite-f941a41"></a> **`wgmma.mma_async.sync.aligned.m64n240k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L26684)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
