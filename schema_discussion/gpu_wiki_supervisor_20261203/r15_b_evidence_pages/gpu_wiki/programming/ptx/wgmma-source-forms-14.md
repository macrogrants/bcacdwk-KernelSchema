# wgmma · 精确指令变体（14）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sync-aligned-m64n32k32-s32-u8-u8-f5aa3f8"></a> **`wgmma.mma_async.sync.aligned.m64n32k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11051)

<a id="form-wgmma-mma-async-sync-aligned-m64n32k32-s32-u8-u8-satfinite-ae845e7"></a> **`wgmma.mma_async.sync.aligned.m64n32k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11096)

<a id="form-wgmma-mma-async-sync-aligned-m64n32k8-f32-tf32-tf32-a99fc17"></a> **`wgmma.mma_async.sync.aligned.m64n32k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3615)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k16-f16-f16-f16-09e006e"></a> **`wgmma.mma_async.sync.aligned.m64n40k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L170)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k16-f32-bf16-bf16-1832492"></a> **`wgmma.mma_async.sync.aligned.m64n40k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L7542)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k16-f32-f16-f16-00fefaa"></a> **`wgmma.mma_async.sync.aligned.m64n40k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L3342)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k32-f16-e4m3-e4m3-becfae9"></a> **`wgmma.mma_async.sync.aligned.m64n40k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L28539)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k32-f16-e4m3-e5m2-841c214"></a> **`wgmma.mma_async.sync.aligned.m64n40k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L35567)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k32-f16-e5m2-e4m3-b8117f8"></a> **`wgmma.mma_async.sync.aligned.m64n40k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L42595)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k32-f16-e5m2-e5m2-32d8e7a"></a> **`wgmma.mma_async.sync.aligned.m64n40k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L49623)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k32-f32-e4m3-e4m3-32749ad"></a> **`wgmma.mma_async.sync.aligned.m64n40k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L28635)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k32-f32-e4m3-e5m2-877f91b"></a> **`wgmma.mma_async.sync.aligned.m64n40k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L35663)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k32-f32-e5m2-e4m3-fcbdbc4"></a> **`wgmma.mma_async.sync.aligned.m64n40k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L42691)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k32-f32-e5m2-e5m2-eca0059"></a> **`wgmma.mma_async.sync.aligned.m64n40k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L49719)

<a id="form-wgmma-mma-async-sync-aligned-m64n40k8-f32-tf32-tf32-d263110"></a> **`wgmma.mma_async.sync.aligned.m64n40k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L11733)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k16-f16-f16-f16-a284b83"></a> **`wgmma.mma_async.sync.aligned.m64n48k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L271)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k16-f32-bf16-bf16-e572f62"></a> **`wgmma.mma_async.sync.aligned.m64n48k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L7654)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k16-f32-f16-f16-d8cc01a"></a> **`wgmma.mma_async.sync.aligned.m64n48k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L3454)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-f16-e4m3-e4m3-1ee1bdc"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L28737)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-f16-e4m3-e5m2-5057e96"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L35765)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-f16-e5m2-e4m3-c1f89f5"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L42793)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-f16-e5m2-e5m2-d6ff86f"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L49821)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-f32-e4m3-e4m3-6cfbfba"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L28834)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-f32-e4m3-e5m2-dfcadeb"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L35862)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-f32-e5m2-e4m3-bc03765"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L42890)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-f32-e5m2-e5m2-db61b55"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L49918)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-s32-s8-s8-81892bb"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L15754)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-s32-s8-s8-satfinite-1a8a6c3"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L15804)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-s32-s8-u8-668be70"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L18926)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-s32-s8-u8-satfinite-4534109"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L18976)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-s32-u8-s8-d335de8"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22098)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-s32-u8-s8-satfinite-791ef48"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22148)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-s32-u8-u8-baef0b7"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L25270)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k32-s32-u8-u8-satfinite-bcfae36"></a> **`wgmma.mma_async.sync.aligned.m64n48k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L25320)

<a id="form-wgmma-mma-async-sync-aligned-m64n48k8-f32-tf32-tf32-c10d461"></a> **`wgmma.mma_async.sync.aligned.m64n48k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L11838)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k16-f16-f16-f16-6e82e51"></a> **`wgmma.mma_async.sync.aligned.m64n56k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L373)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k16-f32-bf16-bf16-44f5705"></a> **`wgmma.mma_async.sync.aligned.m64n56k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L7770)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k16-f32-f16-f16-f4fcb0f"></a> **`wgmma.mma_async.sync.aligned.m64n56k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L3570)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k32-f16-e4m3-e4m3-bfebd25"></a> **`wgmma.mma_async.sync.aligned.m64n56k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L28940)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k32-f16-e4m3-e5m2-5d918ff"></a> **`wgmma.mma_async.sync.aligned.m64n56k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L35968)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k32-f16-e5m2-e4m3-786e7d8"></a> **`wgmma.mma_async.sync.aligned.m64n56k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L42996)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k32-f16-e5m2-e5m2-6217ecf"></a> **`wgmma.mma_async.sync.aligned.m64n56k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L50024)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k32-f32-e4m3-e4m3-11fd719"></a> **`wgmma.mma_async.sync.aligned.m64n56k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L29041)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k32-f32-e4m3-e5m2-aea432a"></a> **`wgmma.mma_async.sync.aligned.m64n56k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L36069)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k32-f32-e5m2-e4m3-95b60d8"></a> **`wgmma.mma_async.sync.aligned.m64n56k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L43097)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k32-f32-e5m2-e5m2-7a0148e"></a> **`wgmma.mma_async.sync.aligned.m64n56k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L50125)

<a id="form-wgmma-mma-async-sync-aligned-m64n56k8-f32-tf32-tf32-80cbbd1"></a> **`wgmma.mma_async.sync.aligned.m64n56k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L11947)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k16-f16-f16-f16-5481e87"></a> **`wgmma.mma_async.sync.aligned.m64n64k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L438)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k16-f32-bf16-bf16-899361d"></a> **`wgmma.mma_async.sync.aligned.m64n64k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2564)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k16-f32-f16-f16-12168fa"></a> **`wgmma.mma_async.sync.aligned.m64n64k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1388)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-f16-e4m3-e4m3-80c6e56"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13537)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-f16-e4m3-e5m2-ff17119"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15533)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-f16-e5m2-e4m3-4cea14b"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17529)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-f16-e5m2-e5m2-e0027a2"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19525)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-f32-e4m3-e4m3-840a62e"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L13639)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-f32-e4m3-e5m2-377b8d2"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15635)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-f32-e5m2-e4m3-41bc8e4"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17631)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-f32-e5m2-e5m2-d705044"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19627)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-s32-s8-s8-6e7d40d"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4809)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-s32-s8-s8-satfinite-965a0ee"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4864)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-s32-s8-u8-ec8a74f"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6921)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-s32-s8-u8-satfinite-817a69b"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L6976)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-s32-u8-s8-c937461"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9033)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-s32-u8-s8-satfinite-bafaf9d"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9088)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-s32-u8-u8-4f65fd4"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11145)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k32-s32-u8-u8-satfinite-d50caa9"></a> **`wgmma.mma_async.sync.aligned.m64n64k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11200)

<a id="form-wgmma-mma-async-sync-aligned-m64n64k8-f32-tf32-tf32-e77a694"></a> **`wgmma.mma_async.sync.aligned.m64n64k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×64×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3717)

<a id="form-wgmma-mma-async-sync-aligned-m64n72k16-f16-f16-f16-7cdc518"></a> **`wgmma.mma_async.sync.aligned.m64n72k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×72×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L479)

<a id="form-wgmma-mma-async-sync-aligned-m64n72k16-f32-bf16-bf16-11a8e17"></a> **`wgmma.mma_async.sync.aligned.m64n72k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×72×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L7893)

<a id="form-wgmma-mma-async-sync-aligned-m64n72k16-f32-f16-f16-7aaf8d9"></a> **`wgmma.mma_async.sync.aligned.m64n72k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×72×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L3693)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
