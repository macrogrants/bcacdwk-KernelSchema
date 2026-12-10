# wgmma · 精确指令变体（9）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-s32-u8-s8-a9a3526"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22326)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-s32-u8-s8-satfinite-129b257"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22396)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-s32-u8-u8-9294a4f"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L25498)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k32-s32-u8-u8-satfinite-f20af48"></a> **`wgmma.mma_async.sync.aligned.m64n112k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L25568)

<a id="form-wgmma-mma-async-sync-aligned-m64n112k8-f32-tf32-tf32-e2754d4"></a> **`wgmma.mma_async.sync.aligned.m64n112k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×112×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L12598)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k16-f16-f16-f16-fcf62b2"></a> **`wgmma.mma_async.sync.aligned.m64n120k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L1061)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k16-f32-bf16-bf16-b89d0bf"></a> **`wgmma.mma_async.sync.aligned.m64n120k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8612)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k16-f32-f16-f16-91aa252"></a> **`wgmma.mma_async.sync.aligned.m64n120k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4412)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k32-f16-e4m3-e4m3-8c2e30f"></a> **`wgmma.mma_async.sync.aligned.m64n120k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L30378)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k32-f16-e4m3-e5m2-1477ca2"></a> **`wgmma.mma_async.sync.aligned.m64n120k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L37406)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k32-f16-e5m2-e4m3-91e032e"></a> **`wgmma.mma_async.sync.aligned.m64n120k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L44434)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k32-f16-e5m2-e5m2-368e99e"></a> **`wgmma.mma_async.sync.aligned.m64n120k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L51462)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k32-f32-e4m3-e4m3-f20e654"></a> **`wgmma.mma_async.sync.aligned.m64n120k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L30503)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k32-f32-e4m3-e5m2-bca4d35"></a> **`wgmma.mma_async.sync.aligned.m64n120k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L37531)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k32-f32-e5m2-e4m3-2395477"></a> **`wgmma.mma_async.sync.aligned.m64n120k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L44559)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k32-f32-e5m2-e5m2-a1ad3c1"></a> **`wgmma.mma_async.sync.aligned.m64n120k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L51587)

<a id="form-wgmma-mma-async-sync-aligned-m64n120k8-f32-tf32-tf32-2c50df0"></a> **`wgmma.mma_async.sync.aligned.m64n120k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×120×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L12747)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k16-f16-f16-f16-ec22173"></a> **`wgmma.mma_async.sync.aligned.m64n128k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L662)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k16-f32-bf16-bf16-f744b4d"></a> **`wgmma.mma_async.sync.aligned.m64n128k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L2842)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k16-f32-f16-f16-685483d"></a> **`wgmma.mma_async.sync.aligned.m64n128k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L1666)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-f16-e4m3-e4m3-b77f995"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14003)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-f16-e4m3-e5m2-79c93b9"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L15999)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-f16-e5m2-e4m3-5fbb08f"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L17995)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-f16-e5m2-e5m2-f47f565"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L19991)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-f32-e4m3-e4m3-2aa9f1b"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L14129)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-f32-e4m3-e5m2-03c8be4"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L16125)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-f32-e5m2-e4m3-83bf5eb"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L18121)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-f32-e5m2-e5m2-c60537e"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L20117)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-s32-s8-s8-dd50d3f"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5057)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-s32-s8-s8-satfinite-83ea72a"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L5132)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-s32-s8-u8-5511dbc"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7169)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-s32-s8-u8-satfinite-9631e15"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L7244)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-s32-u8-s8-dcd7cd1"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9281)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-s32-u8-s8-satfinite-fd5cd43"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L9356)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-s32-u8-u8-a72a0af"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11393)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k32-s32-u8-u8-satfinite-3995bb4"></a> **`wgmma.mma_async.sync.aligned.m64n128k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L11468)

<a id="form-wgmma-mma-async-sync-aligned-m64n128k8-f32-tf32-tf32-f212e71"></a> **`wgmma.mma_async.sync.aligned.m64n128k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×128×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma.hpp#L3981)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k16-f16-f16-f16-29da1da"></a> **`wgmma.mma_async.sync.aligned.m64n136k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L1187)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k16-f32-bf16-bf16-149d430"></a> **`wgmma.mma_async.sync.aligned.m64n136k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8775)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k16-f32-f16-f16-d23cf4e"></a> **`wgmma.mma_async.sync.aligned.m64n136k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4575)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k32-f16-e4m3-e4m3-cf94650"></a> **`wgmma.mma_async.sync.aligned.m64n136k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L30651)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k32-f16-e4m3-e5m2-a6e2e75"></a> **`wgmma.mma_async.sync.aligned.m64n136k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L37679)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k32-f16-e5m2-e4m3-4409a23"></a> **`wgmma.mma_async.sync.aligned.m64n136k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L44707)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k32-f16-e5m2-e5m2-fc66681"></a> **`wgmma.mma_async.sync.aligned.m64n136k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L51735)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k32-f32-e4m3-e4m3-563b458"></a> **`wgmma.mma_async.sync.aligned.m64n136k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L30783)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k32-f32-e4m3-e5m2-a2d22f3"></a> **`wgmma.mma_async.sync.aligned.m64n136k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L37811)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k32-f32-e5m2-e4m3-682eae8"></a> **`wgmma.mma_async.sync.aligned.m64n136k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L44839)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k32-f32-e5m2-e5m2-e33576b"></a> **`wgmma.mma_async.sync.aligned.m64n136k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L51867)

<a id="form-wgmma-mma-async-sync-aligned-m64n136k8-f32-tf32-tf32-ae06bd8"></a> **`wgmma.mma_async.sync.aligned.m64n136k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L12903)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k16-f16-f16-f16-c599623"></a> **`wgmma.mma_async.sync.aligned.m64n144k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L1318)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k16-f32-bf16-bf16-2d83c59"></a> **`wgmma.mma_async.sync.aligned.m64n144k16.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×16；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L8947)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k16-f32-f16-f16-a6d9b24"></a> **`wgmma.mma_async.sync.aligned.m64n144k16.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×16；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L4747)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-f16-e4m3-e4m3-5ab9d40"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L30939)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-f16-e4m3-e5m2-f8c5315"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L37967)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-f16-e5m2-e4m3-9458b8b"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L44995)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-f16-e5m2-e5m2-9fa7e40"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L52023)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-f32-e4m3-e4m3-72973f3"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L31072)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-f32-e4m3-e5m2-54b9c7e"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L38100)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-f32-e5m2-e4m3-93bd50b"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L45128)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-f32-e5m2-e5m2-c7ac2af"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L52156)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-s32-s8-s8-f9d8e85"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16126)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-s32-s8-s8-satfinite-117ef4a"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L16206)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-s32-s8-u8-442d1ae"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L19298)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-s32-s8-u8-satfinite-95bbf13"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L19378)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-s32-u8-s8-fdfcad7"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22470)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-s32-u8-s8-satfinite-f4f11da"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L22550)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-s32-u8-u8-aa0ced5"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L25642)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k32-s32-u8-u8-satfinite-170880c"></a> **`wgmma.mma_async.sync.aligned.m64n144k32.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；启用该变体的饱和规则；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L25722)

<a id="form-wgmma-mma-async-sync-aligned-m64n144k8-f32-tf32-tf32-26b01a5"></a> **`wgmma.mma_async.sync.aligned.m64n144k8.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×8；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L13068)

<a id="form-wgmma-mma-async-sync-aligned-m64n152k16-f16-f16-f16-ae5834b"></a> **`wgmma.mma_async.sync.aligned.m64n152k16.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×16；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_ext.hpp#L1450)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
