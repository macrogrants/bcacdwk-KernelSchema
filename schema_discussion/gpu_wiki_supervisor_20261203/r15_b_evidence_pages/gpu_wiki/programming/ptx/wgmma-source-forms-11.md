# wgmma · 精确指令变体（11）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-f32-e4m3-e4m3-1796318"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L32304)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-f32-e4m3-e5m2-7d32d37"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L39332)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-f32-e5m2-e4m3-13ba4b7"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L46360)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-f32-e5m2-e5m2-ed66588"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L53388)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-s32-s8-s8-8edc9dd"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16460)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-s32-s8-s8-satfinite-dc4d235"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16550)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-s32-s8-u8-6c76d54"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L19632)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-s32-s8-u8-satfinite-679593a"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L19722)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-s32-u8-s8-36005a1"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22804)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-s32-u8-s8-satfinite-1d64bbe"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22894)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-s32-u8-u8-a063849"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L25976)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k32-s32-u8-u8-satfinite-1363c5b"></a> **`wgmma.mma_async.sync.aligned.m64n176k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L26066)

<a id="form-wgmma-mma-async-sync-aligned-m64n176k8-f32-tf32-tf32-cbe7dce"></a> **`wgmma.mma_async.sync.aligned.m64n176k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L13776)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k16-f16-f16-f16-d088a1e"></a> **`wgmma.mma_async.sync.aligned.m64n184k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L2004)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k16-f32-bf16-bf16-de54350"></a> **`wgmma.mma_async.sync.aligned.m64n184k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L9879)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k16-f32-f16-f16-db52111"></a> **`wgmma.mma_async.sync.aligned.m64n184k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L5679)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k32-f16-e4m3-e4m3-6108ab4"></a> **`wgmma.mma_async.sync.aligned.m64n184k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L32482)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k32-f16-e4m3-e5m2-de56d2b"></a> **`wgmma.mma_async.sync.aligned.m64n184k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L39510)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k32-f16-e5m2-e4m3-3f28e8e"></a> **`wgmma.mma_async.sync.aligned.m64n184k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L46538)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k32-f16-e5m2-e5m2-605a09c"></a> **`wgmma.mma_async.sync.aligned.m64n184k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L53566)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k32-f32-e4m3-e4m3-07f7133"></a> **`wgmma.mma_async.sync.aligned.m64n184k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L32631)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k32-f32-e4m3-e5m2-46d4459"></a> **`wgmma.mma_async.sync.aligned.m64n184k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L39659)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k32-f32-e5m2-e4m3-5bc95a9"></a> **`wgmma.mma_async.sync.aligned.m64n184k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L46687)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k32-f32-e5m2-e5m2-33b0a9d"></a> **`wgmma.mma_async.sync.aligned.m64n184k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L53715)

<a id="form-wgmma-mma-async-sync-aligned-m64n184k8-f32-tf32-tf32-ead4a34"></a> **`wgmma.mma_async.sync.aligned.m64n184k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L13965)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k16-f16-f16-f16-29764a6"></a> **`wgmma.mma_async.sync.aligned.m64n192k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L791)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k16-f32-bf16-bf16-bdd8274"></a> **`wgmma.mma_async.sync.aligned.m64n192k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3015)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k16-f32-f16-f16-29f700b"></a> **`wgmma.mma_async.sync.aligned.m64n192k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1839)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-f16-e4m3-e4m3-34e7c1e"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14283)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-f16-e4m3-e5m2-36ca5a5"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16279)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-f16-e5m2-e4m3-7aa8785"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18275)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-f16-e5m2-e5m2-a7b4855"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20271)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-f32-e4m3-e4m3-4686538"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14433)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-f32-e4m3-e5m2-2601796"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16429)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-f32-e5m2-e4m3-77bd316"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18425)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-f32-e5m2-e5m2-dfbebdb"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20421)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-s32-s8-s8-e57f974"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5215)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-s32-s8-s8-satfinite-c5e01b3"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5310)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-s32-s8-u8-68cd675"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7327)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-s32-s8-u8-satfinite-19db702"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7422)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-s32-u8-s8-adb307f"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9439)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-s32-u8-s8-satfinite-2548f51"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9534)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-s32-u8-u8-ca1f3f1"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11551)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k32-s32-u8-u8-satfinite-3022f5d"></a> **`wgmma.mma_async.sync.aligned.m64n192k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11646)

<a id="form-wgmma-mma-async-sync-aligned-m64n192k8-f32-tf32-tf32-28a68e0"></a> **`wgmma.mma_async.sync.aligned.m64n192k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L4147)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k16-f16-f16-f16-32276d7"></a> **`wgmma.mma_async.sync.aligned.m64n200k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L2150)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k16-f32-bf16-bf16-57d7a33"></a> **`wgmma.mma_async.sync.aligned.m64n200k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L10082)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k16-f32-f16-f16-bce53fc"></a> **`wgmma.mma_async.sync.aligned.m64n200k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L5882)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k32-f16-e4m3-e4m3-9487b86"></a> **`wgmma.mma_async.sync.aligned.m64n200k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L32815)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k32-f16-e4m3-e5m2-a508e3d"></a> **`wgmma.mma_async.sync.aligned.m64n200k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L39843)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k32-f16-e5m2-e4m3-129519b"></a> **`wgmma.mma_async.sync.aligned.m64n200k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L46871)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k32-f16-e5m2-e5m2-551a409"></a> **`wgmma.mma_async.sync.aligned.m64n200k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L53899)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k32-f32-e4m3-e4m3-3fd9c24"></a> **`wgmma.mma_async.sync.aligned.m64n200k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L32971)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k32-f32-e4m3-e5m2-238a8f5"></a> **`wgmma.mma_async.sync.aligned.m64n200k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L39999)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k32-f32-e5m2-e4m3-0f270bb"></a> **`wgmma.mma_async.sync.aligned.m64n200k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L47027)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k32-f32-e5m2-e5m2-f088f57"></a> **`wgmma.mma_async.sync.aligned.m64n200k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L54055)

<a id="form-wgmma-mma-async-sync-aligned-m64n200k8-f32-tf32-tf32-28d3793"></a> **`wgmma.mma_async.sync.aligned.m64n200k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×200×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L14161)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k16-f16-f16-f16-5efe30a"></a> **`wgmma.mma_async.sync.aligned.m64n208k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L2301)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k16-f32-bf16-bf16-09dabf4"></a> **`wgmma.mma_async.sync.aligned.m64n208k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L10294)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k16-f32-f16-f16-0e490c7"></a> **`wgmma.mma_async.sync.aligned.m64n208k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L6094)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-f16-e4m3-e4m3-72952ec"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L33163)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-f16-e4m3-e5m2-c63796d"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L40191)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-f16-e5m2-e4m3-1c921f3"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L47219)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-f16-e5m2-e5m2-42fabe5"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L54247)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-f32-e4m3-e4m3-12a784e"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L33320)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-f32-e4m3-e5m2-bc4ae38"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L40348)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-f32-e5m2-e4m3-51caeee"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L47376)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-f32-e5m2-e5m2-a3fe4fa"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L54404)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-s32-s8-s8-ec6293c"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16644)

<a id="form-wgmma-mma-async-sync-aligned-m64n208k32-s32-s8-s8-satfinite-660fdbf"></a> **`wgmma.mma_async.sync.aligned.m64n208k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×208×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16744)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
