# wgmma · 精确指令变体（5）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k16-f32-tf32-tf32-ec55de2"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L15942)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k32-f16-f16-f16-0f27300"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2977)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k32-f32-bf16-bf16-1be6e8b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11651)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k32-f32-f16-f16-413b0a6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7211)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k64-f16-e4m3-e4m3-939c9a6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L36748)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k64-f16-e4m3-e5m2-ebfa144"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L44256)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k64-f16-e5m2-e4m3-5ffdfe1"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L51764)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k64-f16-e5m2-e5m2-278243a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L59272)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k64-f32-e4m3-e4m3-f20ffc6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L36926)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k64-f32-e4m3-e5m2-0345527"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L44434)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k64-f32-e5m2-e4m3-175b763"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L51942)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n232k64-f32-e5m2-e5m2-219a34c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n232k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×232×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L59450)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k16-f32-tf32-tf32-07ae17a"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L16177)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k32-f16-f16-f16-befcc06"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3148)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k32-f32-bf16-bf16-e2b57d2"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L11893)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k32-f32-f16-f16-4f8b6e0"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7453)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-f16-e4m3-e4m3-a790768"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L37146)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-f16-e4m3-e5m2-a9792e3"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L44654)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-f16-e5m2-e4m3-0a30363"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L52162)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-f16-e5m2-e5m2-a5a5aea"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L59670)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-f32-e4m3-e4m3-a3ad970"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L37325)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-f32-e4m3-e5m2-1811715"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L44833)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-f32-e5m2-e4m3-09daa44"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L52341)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-f32-e5m2-e5m2-4eeeee3"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L59849)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-s32-s8-s8-5750638"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L18149)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-s32-s8-s8-satfinite-dc06699"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L18266)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-s32-s8-u8-5956298"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L21601)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-s32-s8-u8-satfinite-3c76729"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L21718)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-s32-u8-s8-9cf46df"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L25053)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-s32-u8-s8-satfinite-2ef1fa0"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L25170)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-s32-u8-u8-d76b6f1"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L28505)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n240k64-s32-u8-u8-satfinite-a6ef71b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n240k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×240×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L28622)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k16-f32-tf32-tf32-6def869"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L16416)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k32-f16-f16-f16-55cd8aa"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3320)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k32-f32-bf16-bf16-1533f48"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L12139)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k32-f32-f16-f16-43d50bd"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7699)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k64-f16-e4m3-e4m3-0c6c340"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L37549)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k64-f16-e4m3-e5m2-a501a05"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L45057)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k64-f16-e5m2-e4m3-527d5ce"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L52565)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k64-f16-e5m2-e5m2-d4cfbf8"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L60073)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k64-f32-e4m3-e4m3-b532db5"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L37732)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k64-f32-e4m3-e5m2-7957f4f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L45240)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k64-f32-e5m2-e4m3-7c8e618"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L52748)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n248k64-f32-e5m2-e5m2-dc1fb9d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n248k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×248×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L60256)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k16-f32-tf32-tf32-e1305cc"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L12360)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k32-f16-f16-f16-39eab1d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L77)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k32-f32-bf16-bf16-ab56fb5"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L7922)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k32-f32-f16-f16-2f504df"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L3482)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-f16-e4m3-e4m3-d3bc995"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L30439)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-f16-e4m3-e5m2-daf6233"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L37947)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-f16-e5m2-e4m3-587d5df"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L45455)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-f16-e5m2-e5m2-dcf1b4f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L52963)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-f32-e4m3-e4m3-d659061"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L30538)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-f32-e4m3-e5m2-9e2c77e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L38046)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-f32-e5m2-e4m3-89265c6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L45554)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-f32-e5m2-e5m2-d12a0c6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L53062)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-s32-s8-s8-ab36c7f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L16630)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-s32-s8-s8-satfinite-f85d411"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L16680)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-s32-s8-u8-b93271b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20082)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-s32-s8-u8-satfinite-3b62953"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20132)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-s32-u8-s8-1afaef6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L23534)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-s32-u8-s8-satfinite-f96b9b9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L23584)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-s32-u8-u8-f04e780"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L26986)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n24k64-s32-u8-u8-satfinite-01d8fab"></a> **`wgmma.mma_async.sp.sync.aligned.m64n24k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×24×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27036)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k16-f32-tf32-tf32-5a69c18"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L4581)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k32-f16-f16-f16-ea5cb0c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L928)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k32-f32-bf16-bf16-4465a46"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3376)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k32-f32-f16-f16-14142b1"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2120)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-f16-e4m3-e4m3-b941710"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L15897)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n256k64-f16-e4m3-e5m2-69bf657"></a> **`wgmma.mma_async.sp.sync.aligned.m64n256k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×256×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L18053)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
