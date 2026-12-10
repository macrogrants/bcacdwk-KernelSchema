# wgmma · 精确指令变体（3）

以完整拼写和数据空间选变体。下列源字符串见于固定修订，适用目标仍查 PTX ISA 及同输入的 ptxas 对照；静态存在不证明某个历史 kernel 执行了该指令。

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k64-f32-e4m3-e4m3-de13732"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L34358)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k64-f32-e4m3-e5m2-5802fd2"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L41866)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k64-f32-e5m2-e4m3-9d4dea5"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L49374)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n168k64-f32-e5m2-e5m2-cf66277"></a> **`wgmma.mma_async.sp.sync.aligned.m64n168k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×168×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L56882)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k16-f32-tf32-tf32-7ae2f2e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3693)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k32-f16-f16-f16-04865c4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L177)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k32-f32-bf16-bf16-b0f4e98"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L2446)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k32-f32-f16-f16-d10b5fc"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1190)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-f16-e4m3-e4m3-1b64eb9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L14330)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-f16-e4m3-e5m2-9cef42f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L16486)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-f16-e5m2-e4m3-7563761"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L18642)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-f16-e5m2-e5m2-96ec102"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L20798)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-f32-e4m3-e4m3-85c2c52"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L14425)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-f32-e4m3-e5m2-36981e6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L16581)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-f32-e5m2-e4m3-7f11e25"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L18737)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-f32-e5m2-e5m2-036f17b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L20893)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-s32-s8-s8-f43476c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L4887)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-s32-s8-s8-satfinite-4454cd7"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L4934)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-s32-s8-u8-1b340b7"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L7223)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-s32-s8-u8-satfinite-5183594"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L7270)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-s32-u8-s8-8b5cc3e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L9559)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-s32-u8-s8-satfinite-c54982e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L9606)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-s32-u8-u8-ee3f636"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L11895)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n16k64-s32-u8-u8-satfinite-54b4273"></a> **`wgmma.mma_async.sp.sync.aligned.m64n16k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×16×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L11942)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k16-f32-tf32-tf32-1d1e682"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L14649)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k32-f16-f16-f16-32fe1ae"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2015)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k32-f32-bf16-bf16-70980ec"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10316)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k32-f32-f16-f16-c6ecb32"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L5876)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-f16-e4m3-e4m3-fb6a29b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L34542)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-f16-e4m3-e5m2-156759b"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L42050)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-f16-e5m2-e4m3-eed60c9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L49558)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-f16-e5m2-e5m2-bf179ef"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L57066)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-f32-e4m3-e4m3-8f51775"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L34697)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-f32-e4m3-e5m2-6058c21"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L42205)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-f32-e5m2-e4m3-c325567"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L49713)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-f32-e5m2-e5m2-0e123c5"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L57221)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-s32-s8-s8-e6912b1"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L17509)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-s32-s8-s8-satfinite-64a285c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L17606)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-s32-s8-u8-4f679eb"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.s32.s8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L20961)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-s32-s8-u8-satfinite-eb2da9f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.s32.s8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L21058)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-s32-u8-s8-46f9e7c"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.s32.u8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L24413)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-s32-u8-s8-satfinite-8e55757"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.s32.u8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L24510)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-s32-u8-u8-96801c4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.s32.u8.u8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27865)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n176k64-s32-u8-u8-satfinite-baeaec9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n176k64.s32.u8.u8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×176×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, u8, u8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L27962)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k16-f32-tf32-tf32-2c6e609"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L14848)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k32-f16-f16-f16-9a1920f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L2167)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k32-f32-bf16-bf16-a401dbe"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L10522)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k32-f32-f16-f16-566810f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L6082)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k64-f16-e4m3-e4m3-c0bc4ca"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L34885)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k64-f16-e4m3-e5m2-8787393"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L42393)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k64-f16-e5m2-e4m3-c8bf8c9"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L49901)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k64-f16-e5m2-e5m2-904ff87"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L57409)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k64-f32-e4m3-e4m3-9dc13db"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L35044)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k64-f32-e4m3-e5m2-717698f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L42552)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k64-f32-e5m2-e4m3-927619e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L50060)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n184k64-f32-e5m2-e5m2-30dc499"></a> **`wgmma.mma_async.sp.sync.aligned.m64n184k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×184×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse_ext.hpp#L57568)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k16-f32-tf32-tf32-1186bf7"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k16.f32.tf32.tf32`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×16；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, tf32, tf32。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L4365)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k32-f16-f16-f16-689a470"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k32.f16.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L769)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k32-f32-bf16-bf16-9a1a77e"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k32.f32.bf16.bf16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, bf16, bf16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L3153)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k32-f32-f16-f16-380b9e6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k32.f32.f16.f16`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×32；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, f16, f16。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L1897)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-f16-e4m3-e4m3-270f3aa"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.f16.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L15537)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-f16-e4m3-e5m2-f14476d"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.f16.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L17693)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-f16-e5m2-e4m3-e886cc3"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.f16.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L19849)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-f16-e5m2-e5m2-ba18326"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.f16.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f16, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L22005)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-f32-e4m3-e4m3-598014f"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.f32.e4m3.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L15697)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-f32-e4m3-e5m2-67c9592"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.f32.e4m3.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e4m3, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L17853)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-f32-e5m2-e4m3-c9ab5a6"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.f32.e5m2.e4m3`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e4m3。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L20009)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-f32-e5m2-e5m2-57ff971"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.f32.e5m2.e5m2`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 f32, e5m2, e5m2。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L22165)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-s32-s8-s8-db2c7c4"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.s32.s8.s8`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L5539)

<a id="form-wgmma-mma-async-sp-sync-aligned-m64n192k64-s32-s8-s8-satfinite-7bac658"></a> **`wgmma.mma_async.sp.sync.aligned.m64n192k64.s32.s8.s8.satfinite`**。warpgroup 发起异步矩阵运算或管理其异步组，消费结果前按同组提交与等待。单条矩阵形状 M×N×K 为 64×192×64；启用该变体的饱和规则；稀疏矩阵变体需配套元数据；格式字段按拼写次序为 s32, s8, s8。 [定版拼写位置](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm90_gmma_sparse.hpp#L5641)

[返回wgmma 专题](operand-and-synchronization-contracts.md#operands) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](operand-and-synchronization-contracts-operands-guide.md#category-0ce000a65)
