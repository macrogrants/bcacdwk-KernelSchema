# wgmma · 精确指令变体（6）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-f16-e5m2-e4m3-74ba170"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L20209)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-f16-e5m2-e5m2-dd2ae2e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L22365)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-f32-e4m3-e4m3-a7fc8e7"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L16081)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-f32-e4m3-e5m2-41f90b0"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L18237)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-f32-e5m2-e4m3-12c09f4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L20393)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-f32-e5m2-e5m2-2ca9aaf"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L22549)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-s32-s8-s8-bfe76a2"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L5751)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-s32-s8-s8-satfinite-e99500f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L5873)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-s32-s8-u8-46b8aa8"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L8087)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-s32-s8-u8-satfinite-08f20cf"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L8209)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-s32-u8-s8-7622953"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L10423)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-s32-u8-s8-satfinite-1d822ed"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L10545)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-s32-u8-u8-e637dde"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L12759)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-s32-u8-u8-satfinite-738d94e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L12881)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k16-f32-tf32-tf32-18a77e9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3793)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k32-f16-f16-f16-6ff2833"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L279)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k32-f32-bf16-bf16-11b3064"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2553)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k32-f32-f16-f16-7585e1e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1297)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-f16-e4m3-e4m3-8286233"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L14523)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-f16-e4m3-e5m2-8e4d698"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L16679)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-f16-e5m2-e4m3-33ad919"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L18835)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-f16-e5m2-e5m2-3221084"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L20991)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-f32-e4m3-e4m3-76b5328"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L14623)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-f32-e4m3-e5m2-544b926"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L16779)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-f32-e5m2-e4m3-ed197bb"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L18935)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-f32-e5m2-e5m2-bb0448c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L21091)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-s32-s8-s8-c100089"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L4983)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-s32-s8-s8-satfinite-e95dbeb"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L5035)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-s32-s8-u8-e1861a0"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L7319)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-s32-s8-u8-satfinite-e08b903"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L7371)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-s32-u8-s8-b7b0f5b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L9655)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-s32-u8-s8-satfinite-e8e3093"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L9707)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-s32-u8-u8-0bbfb3a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L11991)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n32k64-s32-u8-u8-satfinite-32c2683"></a> **`wgmma.mma_async.sp.sync.aligned.m64n32k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×32×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L12043)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k16-f32-tf32-tf32-5b4032e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L12466)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k32-f16-f16-f16-3c6a473"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L183)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k32-f32-bf16-bf16-8120eeb"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8035)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k32-f32-f16-f16-7f83d8e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3595)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k64-f16-e4m3-e4m3-7b1749d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L30642)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k64-f16-e4m3-e5m2-ab2af1d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L38150)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k64-f16-e5m2-e4m3-7310932"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L45658)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k64-f16-e5m2-e5m2-4423f86"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L53166)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k64-f32-e4m3-e4m3-4c03e34"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L30748)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k64-f32-e4m3-e5m2-efe1787"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L38256)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k64-f32-e5m2-e4m3-e67c789"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L45764)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n40k64-f32-e5m2-e5m2-b49063a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n40k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×40×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L53272)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k16-f32-tf32-tf32-9aca1b9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L12581)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k32-f16-f16-f16-0ffb919"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L294)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k32-f32-bf16-bf16-f021362"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8157)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k32-f32-f16-f16-2dd3c8a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3717)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-f16-e4m3-e4m3-53eec6f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L30860)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-f16-e4m3-e5m2-642b761"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L38368)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-f16-e5m2-e4m3-bac3989"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L45876)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-f16-e5m2-e5m2-c6a2de1"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L53384)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-f32-e4m3-e4m3-50fc746"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L30967)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-f32-e4m3-e5m2-b30daf6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L38475)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-f32-e5m2-e4m3-eb62d5a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L45983)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-f32-e5m2-e5m2-25320fe"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L53491)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-s32-s8-s8-740c81e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L16733)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-s32-s8-s8-satfinite-7c4ab3d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L16790)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-s32-s8-u8-17eb567"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20185)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-s32-s8-u8-satfinite-b45d10c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20242)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-s32-u8-s8-45d7815"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L23637)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-s32-u8-s8-satfinite-3acc022"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L23694)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-s32-u8-u8-e0e3152"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27089)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n48k64-s32-u8-u8-satfinite-f7e2d40"></a> **`wgmma.mma_async.sp.sync.aligned.m64n48k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×48×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27146)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n56k16-f32-tf32-tf32-34aa1f6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n56k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L12700)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n56k32-f16-f16-f16-c666868"></a> **`wgmma.mma_async.sp.sync.aligned.m64n56k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L406)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n56k32-f32-bf16-bf16-17a8aad"></a> **`wgmma.mma_async.sp.sync.aligned.m64n56k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L8283)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n56k32-f32-f16-f16-78bc07a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n56k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×56×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3843)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
