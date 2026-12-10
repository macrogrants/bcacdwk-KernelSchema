# wgmma · 精确指令变体（2）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k32-f32-bf16-bf16-de2353b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9358)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k32-f32-f16-f16-e99cad5"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L4918)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k64-f16-e4m3-e4m3-514c123"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L32934)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k64-f16-e4m3-e5m2-f89f491"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L40442)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k64-f16-e5m2-e4m3-d44cc13"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L47950)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k64-f16-e5m2-e5m2-1366b9d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L55458)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k64-f32-e4m3-e4m3-dadef16"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L33076)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k64-f32-e4m3-e5m2-8c83162"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L40584)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k64-f32-e5m2-e4m3-07df30d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L48092)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n136k64-f32-e5m2-e5m2-fe574f7"></a> **`wgmma.mma_async.sp.sync.aligned.m64n136k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×136×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L55600)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k16-f32-tf32-tf32-20fe746"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L13901)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k32-f16-f16-f16-871e9f3"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1431)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k32-f32-bf16-bf16-cba411a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9540)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k32-f32-f16-f16-737bfc9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5100)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-f16-e4m3-e4m3-3d8b60e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L33242)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-f16-e4m3-e5m2-11367cc"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L40750)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-f16-e5m2-e4m3-ab87918"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L48258)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-f16-e5m2-e5m2-fda91d8"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L55766)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-f32-e4m3-e4m3-f706dc0"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L33385)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-f32-e4m3-e5m2-54629c7"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L40893)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-f32-e5m2-e4m3-cfdfb16"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L48401)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-f32-e5m2-e5m2-b1308f9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L55909)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-s32-s8-s8-6c05131"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L17147)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-s32-s8-s8-satfinite-e8570e7"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L17234)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-s32-s8-u8-709c368"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20599)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-s32-s8-u8-satfinite-e8c7d22"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20686)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-s32-u8-s8-33a7393"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L24051)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-s32-u8-s8-satfinite-ced9584"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L24138)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-s32-u8-u8-c54249a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27503)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n144k64-s32-u8-u8-satfinite-b0a1618"></a> **`wgmma.mma_async.sp.sync.aligned.m64n144k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×144×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27590)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k16-f32-tf32-tf32-2337212"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L14080)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k32-f16-f16-f16-4683a24"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1573)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k32-f32-bf16-bf16-3f56c75"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9726)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k32-f32-f16-f16-7070044"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5286)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k64-f16-e4m3-e4m3-3a93d3c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L33555)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k64-f16-e4m3-e5m2-84eefec"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L41063)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k64-f16-e5m2-e4m3-a12b656"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L48571)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k64-f16-e5m2-e5m2-6f2c8d8"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L56079)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k64-f32-e4m3-e4m3-987d9de"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L33702)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k64-f32-e4m3-e5m2-1b00f9c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L41210)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k64-f32-e5m2-e4m3-104fbe4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L48718)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n152k64-f32-e5m2-e5m2-2246ee8"></a> **`wgmma.mma_async.sp.sync.aligned.m64n152k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×152×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L56226)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k16-f32-tf32-tf32-743c8af"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L14265)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k32-f16-f16-f16-3353f92"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1718)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k32-f32-bf16-bf16-15e6781"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L9918)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k32-f32-f16-f16-32825e4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5478)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-f16-e4m3-e4m3-bfd9ae1"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L33877)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-f16-e4m3-e5m2-af211e2"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L41385)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-f16-e5m2-e4m3-966aed4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L48893)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-f16-e5m2-e5m2-052f39f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L56401)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-f32-e4m3-e4m3-0bf826f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L34025)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-f32-e4m3-e5m2-1a49dea"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L41533)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-f32-e5m2-e4m3-fa13eff"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L49041)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-f32-e5m2-e5m2-634c1ad"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L56549)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-s32-s8-s8-35fc1f8"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L17323)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-s32-s8-s8-satfinite-d8b2c8c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L17415)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-s32-s8-u8-e199ade"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20775)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-s32-s8-u8-satfinite-417394e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20867)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-s32-u8-s8-e99e470"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L24227)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-s32-u8-s8-satfinite-6c7bc58"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L24319)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-s32-u8-u8-78366dc"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27679)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n160k64-s32-u8-u8-satfinite-ef9afc2"></a> **`wgmma.mma_async.sp.sync.aligned.m64n160k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×160×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27771)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k16-f32-tf32-tf32-2ab6936"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L14454)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k32-f16-f16-f16-fbb8dbb"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L1864)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k32-f32-bf16-bf16-25f3e5f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10114)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k32-f32-f16-f16-539ef23"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5674)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k64-f16-e4m3-e4m3-820df75"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L34204)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k64-f16-e4m3-e5m2-821e6ff"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L41712)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k64-f16-e5m2-e4m3-c1ece6e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L49220)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k64-f16-e5m2-e5m2-af5ebff"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L56728)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
